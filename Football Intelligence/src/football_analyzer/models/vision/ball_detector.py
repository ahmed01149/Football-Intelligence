# ==========================================================================
# MODULE: models.vision.ball_detector
# ==========================================================================
#
# PURPOSE:
#   M2: Runs a dedicated small-object ball detector.
#
# USED FOR / OUTPUT:
#   Identify visible ball candidates for tracking and control estimation.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/runtime.py, src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/vision/ball_candidate_ranker.py,
#   src/football_analyzer/pipeline/stage_vision.py,
#   src/football_analyzer/data_collection/active_learning.py,
#   src/football_analyzer/training/finetune_ball.py,
#   src/football_analyzer/evaluation/detection_eval.py
#
# WHEN IT RUNS:
#   On selected video frames in stage 1.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   IMPLEMENTED (ball first pass). Runs our trained ball model (best_v2.pt)
#   on one frame and returns candidate ball positions. Nothing else in the
#   vision package is implemented yet.
#
# WHAT THIS FILE DOES:
#   Takes one video frame (a normal OpenCV BGR image) and answers:
#   "where could the ball be in this frame?" — as a list of candidates.
#
# WHY A LIST OF CANDIDATES AND NOT ONE POINT:
#   The model is deliberately run with a very low confidence (0.05) because the
#   ball is only a few pixels wide. That produces several boxes per frame:
#   the ball, sometimes a white boot, sometimes a line on the pitch. Choosing
#   the right one over time is the tracker's job (tracking/ball_tracker.py),
#   not the detector's. The detector stays dumb and complete.
#
# WHAT IT RETURNS:
#   BallCandidate objects: the box centre (x, y) in pixels, the confidence, and
#   the raw box. Centre points are used because the tracker only needs a point.
# ==========================================================================

from __future__ import annotations

from dataclasses import dataclass

from football_analyzer.config import model_registry
from football_analyzer.models.runtime import ModelRuntime


@dataclass(frozen=True)
class BallCandidate:
    """One box the ball model produced, reduced to what the tracker needs."""

    x: float                                  # box centre, pixels from the left
    y: float                                  # box centre, pixels from the top
    conf: float                               # model confidence, 0..1
    box: tuple[float, float, float, float]    # original x1, y1, x2, y2


class BallDetector:
    """Runs the ball model on single frames."""

    def __init__(
        self,
        runtime: ModelRuntime | None = None,
        model_id: str = model_registry.BALL_MODEL_ID,
        imgsz: int | None = None,
        conf: float | None = None,
        weights_path: str | None = None,
    ):
        """
        runtime: shared ModelRuntime. Pass the same one to every detector so the
                 weights are loaded once. A private one is created if omitted.
        imgsz:   inference image size; defaults to the value the model was
                 validated at (1280 for the ball model).
        conf:    minimum confidence; defaults to the registry value (0.05).
        weights_path: load this .pt file directly instead of the registered
                 weights. Handy for comparing a new model before registering it.
        """
        self.model_id = model_id
        self._runtime = runtime or ModelRuntime()
        spec = model_registry.get_spec(model_id)
        self.imgsz = imgsz or spec.imgsz
        self.conf = spec.conf if conf is None else conf
        self._weights_path = weights_path
        self._model = None

    # ------------------------------------------------------------------ model
    def _ensure_model(self):
        """Load the weights on first use, not in __init__ (keeps startup fast)."""
        if self._model is None:
            if self._weights_path:
                from ultralytics import YOLO

                self._model = YOLO(self._weights_path)
            else:
                self._model = self._runtime.load(self.model_id)
        return self._model

    # ----------------------------------------------------------------- detect
    def detect(self, frame) -> list[BallCandidate]:
        """Return every ball candidate in one frame, best confidence first.

        frame: an OpenCV image (numpy array, BGR, as read from the video).
        Returns an empty list when the model sees nothing.
        """
        model = self._ensure_model()

        # verbose=False keeps the library from printing a line per frame.
        result = model.predict(
            frame,
            imgsz=self.imgsz,
            conf=self.conf,
            device=self._runtime.device,
            verbose=False,
        )[0]

        candidates: list[BallCandidate] = []
        for box in result.boxes:
            x1, y1, x2, y2 = (float(v) for v in box.xyxy[0])
            candidates.append(
                BallCandidate(
                    x=(x1 + x2) / 2.0,
                    y=(y1 + y2) / 2.0,
                    conf=float(box.conf[0]),
                    box=(x1, y1, x2, y2),
                )
            )

        # Highest confidence first: the tracker's tie-breaking expects that
        # order, and the first candidate is the model's best guess.
        candidates.sort(key=lambda c: c.conf, reverse=True)
        return candidates

    # ---------------------------------------------------------------- release
    def release(self) -> None:
        """Free the model this detector loaded (safe to call twice)."""
        if self._model is not None:
            self._runtime.release(self.model_id)
            self._model = None
