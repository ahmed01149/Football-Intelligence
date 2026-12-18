# ==========================================================================
# MODULE: tracking.track_smoother
# ==========================================================================
#
# PURPOSE:
#   Applies cautious trajectory smoothing and rejects physically implausible jumps.
#
# USED FOR / OUTPUT:
#   More stable movement/speed estimates.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tracking/player_tracker.py, src/football_analyzer/tracking/ball_tracker.py
#
# USED BY (downstream modules):
#   src/football_analyzer/analytics/movement_metrics.py,
#   src/football_analyzer/pipeline/stage_tracking.py
#
# WHEN IT RUNS:
#   After raw tracking in stage 2.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   IMPLEMENTED (ball first pass): gap interpolation and jump rejection.
#   Nothing here is ball-specific, so player tracks can reuse it later.
#
# WHAT THIS FILE DOES — and why interpolation is here, not in the tracker:
#   The tracker returns a position only on frames where it actually accepted a
#   detection. With stride 3 (we run the model on every third frame) that
#   leaves two kinds of holes in the path:
#     1. the two frames between two kept frames (always holes),
#     2. stretches where the model simply did not see the ball.
#   This module fills SHORT holes with a straight line between the two known
#   positions, and leaves long holes empty on purpose.
#
#   The distinction matters: a tracked point is something the model measured,
#   an interpolated point is a guess that happens to be in a plausible place.
#   Downstream code (passes, shots, possession) must be able to tell them
#   apart, so interpolation is a separate, explicit step with its own limits
#   instead of something the tracker quietly does.
#
#   Numbers (from config/model_registry.BALL_INTERPOLATION_SETTINGS):
#     - stride_gap 5: on the stride-3 timeline, fill holes up to 5 kept frames
#       long (= 15 video frames = half a second at 30 fps).
#     - frame_gap 2: on the full timeline, fill the 2-frame holes that stride
#       sampling itself creates.
#   Longer holes stay empty. A straight line across a second of missing ball is
#   fiction, and it would poison pass/shot detection later.
# ==========================================================================

from __future__ import annotations

from typing import Sequence

from football_analyzer.config import model_registry

# A position is [x, y] in pixels, or None when the ball is not known there.
Position = list[float] | None


def fill_gaps(positions: Sequence[Position], max_gap: int) -> list[Position]:
    """Fill holes of at most `max_gap` entries with a straight line.

    positions: list of [x, y] or None, one entry per frame.
    max_gap:   the longest hole (in frames) that is allowed to be filled.
    returns:   a NEW list; the input is not modified.

    Example: [A, None, None, B] with max_gap >= 2 becomes
             [A, A+1/3*(B-A), A+2/3*(B-A), B].
    Holes longer than max_gap, and holes at the very start or end of the clip
    (no known position on one side), are left as None.
    """
    out: list[Position] = list(positions)
    n = len(out)
    i = 0
    while i < n:
        if out[i] is not None:
            i += 1
            continue

        # Found a hole: find where it ends.
        j = i
        while j < n and out[j] is None:
            j += 1

        # Only fill when we know both ends and the hole is short enough.
        if i > 0 and j < n and (j - i) <= max_gap:
            start, end = out[i - 1], out[j]
            span = j - i + 1          # number of steps between the two known points
            for k in range(i, j):
                t = (k - i + 1) / span
                out[k] = [
                    start[0] + (end[0] - start[0]) * t,
                    start[1] + (end[1] - start[1]) * t,
                ]
        i = j
    return out


def reject_impossible_jumps(
    positions: Sequence[Position],
    max_jump_px: float = 150.0,
    neighbours: int = 2,
) -> list[Position]:
    """Turn single positions that teleport into None so fill_gaps can redo them.

    A position is dropped when it is far from BOTH the position before it and
    the position after it, but those two agree with each other. That is the
    signature of the tracker latching onto the wrong object for one frame
    (a boot, a linesman) rather than the ball actually moving.

    positions:  list of [x, y] or None.
    max_jump_px: allowed distance in pixels between neighbouring kept frames.
    neighbours: how many known positions on each side to compare against.

    This is OFF by default in the runner: it is a safety net for noisy clips,
    and switching it on changes the numbers we already measured.
    """
    out: list[Position] = list(positions)
    n = len(out)

    for i in range(n):
        if out[i] is None:
            continue

        before = [out[k] for k in range(i - 1, max(-1, i - 1 - neighbours), -1) if out[k] is not None]
        after = [out[k] for k in range(i + 1, min(n, i + 1 + neighbours)) if out[k] is not None]

        # Only act when we have evidence on both sides.
        if not before or not after:
            continue

        def far(point, others) -> bool:
            return all(
                ((point[0] - o[0]) ** 2 + (point[1] - o[1]) ** 2) ** 0.5 > max_jump_px
                for o in others
            )

        # Isolated outlier: far from its neighbours, while the neighbours are
        # close to each other. Then the point in the middle is the odd one out.
        if far(out[i], before + after) and not far(before[0], [after[0]]):
            out[i] = None

    return out


def smooth_ball_path(
    positions: Sequence[Position],
    max_gap: int | None = None,
    reject_jumps_px: float | None = None,
) -> list[Position]:
    """The full ball smoothing recipe: optional jump rejection, then gap filling.

    max_gap:        longest hole to fill (default: BALL_INTERPOLATION_SETTINGS).
    reject_jumps_px: when set, drop implausible single-frame jumps first.
    """
    gap = model_registry.BALL_INTERPOLATION_SETTINGS["frame_gap"] if max_gap is None else max_gap
    path = list(positions)
    if reject_jumps_px:
        path = reject_impossible_jumps(path, max_jump_px=reject_jumps_px)
    return fill_gaps(path, gap)
