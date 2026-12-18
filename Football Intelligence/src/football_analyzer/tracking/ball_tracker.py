# ==========================================================================
# MODULE: tracking.ball_tracker
# ==========================================================================
#
# PURPOSE:
#   Links ball candidates over time, allowing brief loss of visibility.
#
# USED FOR / OUTPUT:
#   Ball path evidence for contacts, carries, passes and shots.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/vision/ball_candidate_ranker.py, src/football_analyzer/contracts/tracks.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tracking/track_smoother.py,
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/state/ball_contact_candidates.py,
#   src/football_analyzer/events/shot_detector.py,
#   src/football_analyzer/events/goalkeeper_event_detector.py,
#   src/football_analyzer/visualization/draw_detections.py,
#   src/football_analyzer/pipeline/stage_tracking.py,
#   src/football_analyzer/evaluation/tracking_eval.py
#
# WHEN IT RUNS:
#   Every selected frame after M2.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   IMPLEMENTED (ball first pass). Single-target tracker for the ball only.
#   Player tracking is a separate module and is not implemented.
#
# HOW IT WORKS (read this once, the code below is short):
#   The detector gives us several candidate boxes per frame. The tracker keeps
#   one remembered position (self.pos) and one velocity (self.vel) — where the
#   ball is and how fast it is moving in pixels per frame.
#
#   For every new frame it predicts where the ball should be:
#       predicted = pos + velocity * frames_since_last_seen
#   Then it looks at the candidates:
#     1. Any candidate inside a "gate" (a circle of radius ~100 px around the
#        prediction) is a possible ball. Among those it prefers high confidence
#        and a short distance from the prediction.
#     2. If nothing is inside the gate, the ball may have been kicked hard. It
#        accepts the best candidate outside the gate only if its confidence is
#        high (jump_conf), otherwise it treats the frame as "ball not visible".
#     3. If it has no track at all yet, it needs a confident box to start one
#        (init_conf).
#
#   When it accepts a detection it does not jump straight to it. It moves part
#   of the way (alpha), which removes the shaking you see when you draw the raw
#   boxes frame by frame.
#
#   When the ball is lost for more than max_miss frames the track is dropped
#   and the tracker waits for a confident new start. This stops it from
#   following a player's white boot forever after losing the real ball.
#
# WHAT IT RETURNS:
#   [x, y] for frames where the ball was found, None where it was not.
#   Turning the None gaps into positions is interpolation, and that lives in
#   tracking/track_smoother.py on purpose: a tracked point is a measurement,
#   an interpolated point is a guess, and we want to be able to tell them apart.
# ==========================================================================

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

import numpy as np

from football_analyzer.config import model_registry


@dataclass(frozen=True)
class TrackerParams:
    """The six numbers the tracker needs. Defaults come from the registry."""

    gate: float        # pixels: how far from the prediction a box may be
    max_miss: int      # frames to keep predicting after the ball disappears
    alpha: float       # 0..1: how much of the new detection we believe
    init_conf: float   # confidence needed to start a new track
    jump_conf: float   # confidence needed to jump outside the gate
    track_conf: float  # confidence needed to keep an existing track

    @classmethod
    def from_registry(cls) -> "TrackerParams":
        """Build the parameters from config/model_registry.BALL_TRACKER_SETTINGS."""
        return cls(**model_registry.BALL_TRACKER_SETTINGS)


def _as_xy_conf(candidate) -> tuple[float, float, float]:
    """Accept either a BallCandidate or a plain (x, y, conf) sequence."""
    if hasattr(candidate, "x") and hasattr(candidate, "conf"):
        return float(candidate.x), float(candidate.y), float(candidate.conf)
    x, y, conf = candidate[0], candidate[1], candidate[2]
    return float(x), float(y), float(conf)


class BallTracker:
    """Single-target tracker: follows the ball, one frame at a time."""

    def __init__(self, params: TrackerParams | None = None):
        self.params = params or TrackerParams.from_registry()
        self.reset()

    def reset(self) -> None:
        """Forget everything. Call this when starting a new video."""
        self.pos: np.ndarray | None = None    # last known position, pixels
        self.vel = np.zeros(2)                # pixels per frame
        self.miss = 0                         # frames since the last real detection

    # ------------------------------------------------------------------ update
    def update(self, candidates: Iterable) -> list[float] | None:
        """Feed one frame's candidates, get the ball position for that frame.

        candidates: list of BallCandidate (or (x, y, conf) tuples) from the
                    detector for THIS frame. Empty list = nothing detected.
        returns:    [x, y] if the ball is considered visible, else None.
        """
        p = self.params
        dets = [_as_xy_conf(c) for c in candidates]

        pick: tuple[float, float, float] | None = None

        if dets:
            tracking = self.pos is not None and self.miss <= p.max_miss

            if tracking:
                # Where we expect the ball now, and how tolerant to be:
                # the gate grows a little for every missed frame, because a
                # fast ball travels further while we cannot see it.
                predicted = self.pos + self.vel * (self.miss + 1)
                gate = p.gate * (1 + 0.25 * self.miss)

                # While the track is fresh we accept very weak boxes; after a
                # few misses we demand more, otherwise any grass speck wins.
                need_conf = p.track_conf if self.miss <= 5 else 0.20

                inside = []
                for det in dets:
                    dist = float(np.hypot(det[0] - predicted[0], det[1] - predicted[1]))
                    if dist <= gate and det[2] >= need_conf:
                        inside.append((det, dist))

                if inside:
                    # Score = confidence minus a small penalty for distance:
                    # among two similar boxes, the one closer to the prediction
                    # is more likely to be the same ball.
                    pick = max(inside, key=lambda t: t[0][2] - 0.3 * t[1] / gate)[0]
                else:
                    # Nothing near the prediction: the ball may have been kicked
                    # away. Only a confident box is allowed to move the track.
                    best = max(dets, key=lambda d: d[2])
                    if best[2] >= p.jump_conf:
                        pick = best
            else:
                # No usable track yet (or it was dropped): start a new one, but
                # only from a box we trust enough.
                best = max(dets, key=lambda d: d[2])
                if best[2] >= p.init_conf:
                    pick = best

        if pick is None:
            # Nothing accepted this frame: count the miss and, if the ball has
            # been gone too long, drop the track so we do not keep predicting
            # an imaginary ball forever.
            self.miss += 1
            if self.pos is not None and self.miss > p.max_miss:
                self.pos, self.vel = None, np.zeros(2)
            return None

        detected = np.array(pick[:2], dtype=float)

        if self.pos is None or self.miss > p.max_miss:
            # First position of a new track: start here, no velocity yet.
            self.pos, self.vel = detected, np.zeros(2)
        else:
            # Smooth update: move part of the way towards the detection, and
            # update the velocity from how far we actually moved.
            steps = self.miss + 1
            new_pos = p.alpha * detected + (1 - p.alpha) * (self.pos + self.vel * steps)
            self.vel = (new_pos - self.pos) / steps
            self.pos = new_pos

        self.miss = 0
        return [float(self.pos[0]), float(self.pos[1])]

    # ------------------------------------------------------------------- batch
    def update_sequence(self, detections_per_frame: Sequence[Iterable]) -> list[list[float] | None]:
        """Convenience wrapper: run update() over a whole list of frames."""
        return [self.update(dets) for dets in detections_per_frame]
