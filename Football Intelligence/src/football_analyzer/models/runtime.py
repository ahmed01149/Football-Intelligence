# ==========================================================================
# MODULE: models.runtime
# ==========================================================================
#
# PURPOSE:
#   Loads and releases model weights; chooses CPU/GPU and batching with memory limits.
#
# USED FOR / OUTPUT:
#   Control GPU memory on a 6GB-class laptop.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/model_registry.py
#
# USED BY (downstream modules):
#   src/football_analyzer/models/vision/player_detector.py,
#   src/football_analyzer/models/vision/ball_detector.py,
#   src/football_analyzer/models/vision/pitch_keypoint_detector.py,
#   src/football_analyzer/models/identity/team_classifier.py,
#   src/football_analyzer/models/identity/player_reid.py,
#   src/football_analyzer/models/identity/jersey_number_reader.py,
#   src/football_analyzer/models/recognition/temporal_event_classifier.py,
#   src/football_analyzer/models/recognition/tactical_sequence_model.py,
#   src/football_analyzer/models/language/report_llm.py,
#   src/football_analyzer/models/advanced/player_pose_model.py,
#   src/football_analyzer/models/advanced/ball_flight_model.py,
#   src/football_analyzer/pipeline/resource_manager.py
#
# WHEN IT RUNS:
#   On demand during inference stages.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   IMPLEMENTED for YOLO (.pt) weights only, which is what M2_ball needs.
#   Loads one model at a time, keeps it in memory, and releases it on request.
#
# WHAT THIS FILE DOES:
#   - Picks the device: GPU if one is available and allowed, otherwise CPU.
#   - Loads a model by ID through config.model_registry, so no code anywhere
#     else has to know a file name or a path.
#   - Keeps loaded models in a small cache so the 40 MB ball model is read
#     from disk once per run, not once per frame.
#   - Releases the models (frees GPU memory) when a job finishes.
#
# WHY IT IS SEPARATE FROM THE DETECTORS:
#   The detectors should only describe WHAT to detect. Loading weights, choosing
#   the device and freeing memory is bookkeeping that every model needs, and it
#   is the only place that has to change if we later add batching or a second GPU.
# ==========================================================================

from __future__ import annotations

from pathlib import Path
from typing import Any

from football_analyzer.config import model_registry


class ModelRuntime:
    """Owns the loaded weights and the device choice for one job."""

    def __init__(self, device: str | None = None, weights_dir: str | Path | None = None):
        """
        device: "auto" (default) = GPU if there is one, else CPU.
                "cpu"  = force CPU (slow for the ball model: ~1 s per frame).
                "0", "1", ... = force that GPU index.
        weights_dir: optional folder that holds the .pt files. When omitted,
                config.model_registry decides (models/weights/ or the
                FOOTBALL_WEIGHTS_DIR environment variable).
        """
        self._requested_device = (device or "auto").lower()
        self._weights_dir = Path(weights_dir).expanduser() if weights_dir else None
        self._loaded: dict[str, Any] = {}

    # ------------------------------------------------------------------ device
    @property
    def device(self) -> str:
        """The device string handed to the model library: 'cpu' or a GPU index."""
        if self._requested_device not in ("auto", ""):
            return self._requested_device
        try:
            import torch  # imported here so this module also works without torch

            if torch.cuda.is_available():
                return "0"
        except Exception:
            pass
        return "cpu"

    @property
    def is_gpu(self) -> bool:
        return self.device != "cpu"

    # ------------------------------------------------------------------- load
    def weights_path(self, model_id: str) -> Path:
        """Resolve a model ID to an existing .pt file (raises with instructions)."""
        if self._weights_dir is not None:
            spec = model_registry.get_spec(model_id)
            if not spec.weights_file:
                raise FileNotFoundError(f"Model {model_id!r} has no trained weights yet.")
            path = self._weights_dir / spec.weights_file
            if not path.is_file():
                raise FileNotFoundError(
                    f"Weight file not found: {path}\n"
                    f"Put {spec.weights_file} in {self._weights_dir}."
                )
            return path
        return model_registry.resolve_weights(model_id)

    def load(self, model_id: str = model_registry.BALL_MODEL_ID):
        """Load (once) and return the model object for a model ID.

        Returns an ultralytics.YOLO instance. Cached, so calling this in a loop
        is cheap; the file is read from disk only the first time.
        """
        if model_id in self._loaded:
            return self._loaded[model_id]

        path = self.weights_path(model_id)

        # Imported lazily: importing ultralytics/torch costs a few seconds and
        # the desktop app should start without it when no model is needed.
        from ultralytics import YOLO

        model = YOLO(str(path))
        self._loaded[model_id] = model
        return model

    # ---------------------------------------------------------------- release
    def release(self, model_id: str | None = None) -> None:
        """Drop one model (or all of them) and free the memory it held."""
        if model_id is None:
            self._loaded.clear()
        else:
            self._loaded.pop(model_id, None)

        # Ask the GPU allocator to return unused memory. Harmless on CPU.
        try:
            import torch

            if torch.cuda.is_available():
                torch.cuda.empty_cache()
        except Exception:
            pass

    def __enter__(self) -> "ModelRuntime":
        return self

    def __exit__(self, *exc_info) -> None:
        self.release()
