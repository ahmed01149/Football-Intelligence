# ==========================================================================
# MODULE: config.model_registry
# ==========================================================================
#
# PURPOSE:
#   Maps model IDs M1–M9 and optional models to weights, runtime, device, and versions.
#
# USED FOR / OUTPUT:
#   Select and audit model configurations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/paths.py
#
# USED BY (downstream modules):
#   src/football_analyzer/config/settings.py, src/football_analyzer/models/runtime.py,
#   src/football_analyzer/desktop/views/settings_view.py,
#   src/football_analyzer/training/export_models.py
#
# WHEN IT RUNS:
#   At model load and before a job.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   IMPLEMENTED for M2 (ball) only. The other model IDs (M1, M3–M9) are
#   declared with weights=None because no trained model exists for them yet;
#   asking for them raises a clear error instead of pretending they work.
#
# WHAT THIS FILE DOES:
#   1. Knows where weight files live (models/weights/ at the repository root).
#   2. Maps a model ID (e.g. "M2_ball") to its weight file name and to the
#      inference settings that model was validated with (image size, confidence).
#   3. Holds the ball tracking / interpolation settings in one place so no
#      numbers are buried inside the tracking code.
#
# NOTE: the weight file itself is NOT in the repository (models/weights/* is
#       git-ignored because the file is ~40 MB). Put best_v2.pt there yourself,
#       or point the environment variable FOOTBALL_WEIGHTS_DIR at a folder that
#       contains it.
# ==========================================================================

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

# --------------------------------------------------------------------------
# Where weights live.
# --------------------------------------------------------------------------
# This file sits at <repo>/src/football_analyzer/config/model_registry.py,
# so parents[3] is the folder "Football Intelligence" (note the space in its
# name — always quote the path in the terminal).
REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_WEIGHTS_DIR = REPO_ROOT / "models" / "weights"

# Escape hatch for machines where the weights live somewhere else
# (for example D:\models\weights on a laptop with a small C: drive).
WEIGHTS_DIR_ENV = "FOOTBALL_WEIGHTS_DIR"


def weights_dir() -> Path:
    """Return the folder that holds the .pt files."""
    override = os.environ.get(WEIGHTS_DIR_ENV)
    if override:
        return Path(override).expanduser().resolve()
    return DEFAULT_WEIGHTS_DIR


# --------------------------------------------------------------------------
# One entry per model: ID -> weight file + how to run it.
# --------------------------------------------------------------------------
@dataclass(frozen=True)
class ModelSpec:
    """Everything needed to load one model and run it the way it was validated."""

    model_id: str          # the ID used across the project, e.g. "M2_ball"
    weights_file: str      # file name inside weights_dir(); None = not trained yet
    imgsz: int             # inference image size the model was validated at
    conf: float            # minimum confidence accepted from the model
    description: str       # one line, for logs and the settings screen


# Ball model: YOLO11m, single "ball" class, trained by us (best_v2.pt).
# Numbers below are the ones used for every result we measured so far:
#   - imgsz 1280: the ball is a few pixels wide, so a small input loses it.
#   - conf 0.05: very low on purpose — the tracker decides which box is the
#     real ball, so we would rather see candidates than miss the ball.
BALL_MODEL_ID = "M2_ball"
BALL_WEIGHTS_FILE = "best_v2.pt"
BALL_IMGSZ = 1280
BALL_CONF = 0.05

# Run the detector on every Nth frame only. 3 = one third of the work, and on
# our clips it lost about 1% of ball frames compared with every frame.
BALL_STRIDE = 3

MODEL_REGISTRY: dict[str, ModelSpec] = {
    BALL_MODEL_ID: ModelSpec(
        model_id=BALL_MODEL_ID,
        weights_file=BALL_WEIGHTS_FILE,
        imgsz=BALL_IMGSZ,
        conf=BALL_CONF,
        description="Dedicated ball detector (YOLO11m, single class).",
    ),
    # --- Not trained yet: declared so the rest of the project can name them ---
    "M1_players": ModelSpec("M1_players", None, 0, 0.0, "Player detector (not trained yet)."),
    "M3_pitch_keypoints": ModelSpec("M3_pitch_keypoints", None, 0, 0.0, "Pitch keypoints (not trained yet)."),
    "M4_team_classifier": ModelSpec("M4_team_classifier", None, 0, 0.0, "Team/role classifier (not wired in yet)."),
    "M5_reid": ModelSpec("M5_reid", None, 0, 0.0, "Player re-identification (not trained yet)."),
    "M6_jersey_ocr": ModelSpec("M6_jersey_ocr", None, 0, 0.0, "Jersey number reader (not trained yet)."),
    "M7_event_model": ModelSpec("M7_event_model", None, 0, 0.0, "Event model (not trained yet)."),
    "M8_tactical_sequence": ModelSpec("M8_tactical_sequence", None, 0, 0.0, "Tactical sequence model (not trained yet)."),
    "M9_report_llm": ModelSpec("M9_report_llm", None, 0, 0.0, "Report language model (not wired in yet)."),
}


# --------------------------------------------------------------------------
# Ball tracking + interpolation settings (one place, no magic numbers).
# --------------------------------------------------------------------------
# The tracker decides, frame by frame, which detection (if any) is the ball.
BALL_TRACKER_SETTINGS: dict[str, float] = {
    # How far (pixels) a detection may be from the predicted position and
    # still count as the same ball. 100 px is roughly a few metres on a
    # broadcast wide shot.
    "gate": 100.0,
    # How many stride-frames the tracker keeps predicting after the ball
    # disappears before it gives up and starts a fresh track.
    "max_miss": 20,
    # Smoothing factor for the position update: 0.7 = trust the new detection
    # 70%, keep 30% of the predicted position (stops the box shaking).
    "alpha": 0.7,
    # Confidence needed to START a new track when we have no ball yet.
    "init_conf": 0.35,
    # Confidence needed to jump to a detection outside the gate (the ball was
    # probably kicked far away, or the tracker latched onto something wrong).
    "jump_conf": 0.60,
    # Confidence needed to keep an existing track when it is inside the gate.
    "track_conf": 0.08,
}

# Interpolation = filling short gaps with a straight line between the two
# known positions. Two passes, exactly as validated on our clips:
BALL_INTERPOLATION_SETTINGS: dict[str, int] = {
    # pass 1: on the stride-3 timeline, fill gaps up to 5 stride-frames
    # (= 15 video frames). Longer gaps stay empty on purpose: a straight line
    # across 15+ frames is a guess, not a measurement.
    "stride_gap": 5,
    # pass 2: on the full timeline, fill gaps up to 2 frames (the gaps that
    # stride-3 sampling itself creates between two kept frames).
    "frame_gap": 2,
}


def get_spec(model_id: str) -> ModelSpec:
    """Return the spec for a model ID, or raise a readable error."""
    try:
        return MODEL_REGISTRY[model_id]
    except KeyError:
        known = ", ".join(sorted(MODEL_REGISTRY))
        raise KeyError(f"Unknown model ID {model_id!r}. Known IDs: {known}") from None


def resolve_weights(model_id: str) -> Path:
    """Full path to a model's weight file, after checking it exists.

    Fails early and with instructions instead of letting the model library
    print a confusing download error.
    """
    spec = get_spec(model_id)
    if not spec.weights_file:
        raise FileNotFoundError(
            f"Model {model_id!r} has no trained weights yet "
            f"({spec.description})"
        )
    path = weights_dir() / spec.weights_file
    if not path.is_file():
        raise FileNotFoundError(
            f"Weight file not found: {path}\n"
            f"Put {spec.weights_file} in {weights_dir()} "
            f"or set {WEIGHTS_DIR_ENV} to the folder that contains it."
        )
    return path
