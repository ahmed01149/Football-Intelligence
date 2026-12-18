#!/usr/bin/env python3
# ==========================================================================
# SCRIPT: scripts/run_ball_tracking.py
# ==========================================================================
#
# PURPOSE:
#   Run the ball pipeline end to end on ONE video: detect -> track ->
#   interpolate -> draw -> save. This is the smallest thing that proves the
#   ball modules work together; it is not the full match pipeline.
#
# WHY THIS SCRIPT EXISTS:
#   The package is still a scaffold: pipeline/stage_vision.py and
#   pipeline/stage_tracking.py do not call anything yet. Until they do, this
#   script is the way to run and check the ball code on a real clip.
#
# USAGE (from the "Football Intelligence" folder):
#   pip install ultralytics opencv-python
#   python scripts/run_ball_tracking.py --video my_clip.mp4
#   python scripts/run_ball_tracking.py --video my_clip.mp4 --out out.mp4 --json out.json
#   python scripts/run_ball_tracking.py --video my_clip.mp4 --model M2_ball --device cpu
#   python scripts/run_ball_tracking.py --video my_clip.mp4 --max-frames 150   # quick test
#
#   The weight file must be at models/weights/best_v2.pt (or point
#   FOOTBALL_WEIGHTS_DIR at the folder that holds it). You can also pass
#   --model path/to/other.pt to try a different .pt without registering it.
#
# WHAT IT WRITES:
#   1. An mp4 with the ball circled and its last 12 positions drawn as a trail.
#   2. A JSON file with, for every frame, the ball position (or null) plus
#      counters that say how many frames were really detected vs filled in.
#
# TWO PASSES OVER THE VIDEO, AND WHY:
#   Pass 1 reads the video once and only keeps numbers (detections and tracked
#   positions) — no frames in memory, so a 90-minute match does not eat 20 GB
#   of RAM. Then interpolation is computed over the whole timeline, because it
#   needs to see the hole AND the position after it. Pass 2 reads the video a
#   second time and draws, now that every frame's position is known.
# ==========================================================================

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

# Make "src/" importable without installing the package.
REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import cv2  # noqa: E402  (after the sys.path line on purpose)

from football_analyzer.config import model_registry  # noqa: E402
from football_analyzer.models.runtime import ModelRuntime  # noqa: E402
from football_analyzer.models.vision.ball_detector import BallDetector  # noqa: E402
from football_analyzer.tracking.ball_tracker import BallTracker  # noqa: E402
from football_analyzer.tracking.track_smoother import (  # noqa: E402
    fill_gaps,
    reject_impossible_jumps,
)


def parse_args() -> argparse.Namespace:
    ap = argparse.ArgumentParser(
        description="Detect, track and interpolate the ball in one video.",
    )
    ap.add_argument("--video", required=True, help="Input video file.")
    ap.add_argument("--out", default=None, help="Output mp4 (default: <video>_ball_track.mp4).")
    ap.add_argument("--json", dest="json_out", default=None, help="Output JSON (default: same name as --out, .json).")
    ap.add_argument("--model", default=model_registry.BALL_MODEL_ID,
                    help="Model ID from the registry (default M2_ball) or a path to a .pt file.")
    ap.add_argument("--imgsz", type=int, default=None, help="Inference size (default: registry value, 1280).")
    ap.add_argument("--conf", type=float, default=None, help="Detector confidence (default: registry value, 0.05).")
    ap.add_argument("--stride", type=int, default=model_registry.BALL_STRIDE,
                    help="Run the detector on every Nth frame (default 3).")
    ap.add_argument("--device", default="auto", help="auto | cpu | 0 (GPU index).")
    ap.add_argument("--max-frames", type=int, default=None, help="Stop after N frames (quick tests).")
    ap.add_argument("--no-video", action="store_true", help="Skip the mp4, only write the JSON.")
    ap.add_argument("--reject-jumps", type=float, default=None,
                    help="Drop single-frame jumps larger than this many pixels before filling gaps.")
    ap.add_argument("--trail", type=int, default=12, help="How many past positions to draw (default 12).")
    return ap.parse_args()


def open_video(path: Path) -> tuple[cv2.VideoCapture, float, int, int]:
    """Open a video and return (capture, fps, width, height). Raises if unreadable."""
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise SystemExit(f"Cannot open video: {path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    return cap, fps, width, height


def main() -> int:
    args = parse_args()
    video = Path(args.video).expanduser()
    if not video.is_file():
        raise SystemExit(f"Video not found: {video}")

    out_video = Path(args.out) if args.out else video.with_name(video.stem + "_ball_track.mp4")
    out_json = Path(args.json_out) if args.json_out else out_video.with_suffix(".json")

    # A model ID ("M2_ball") goes through the registry; a file path is used as is.
    model_arg = args.model
    weights_path = None
    if model_arg.lower().endswith(".pt") or Path(model_arg).is_file():
        weights_path = str(Path(model_arg).expanduser())
        model_label = Path(weights_path).name
    else:
        model_label = model_arg

    runtime = ModelRuntime(device=args.device)
    detector = BallDetector(
        runtime=runtime,
        model_id=model_registry.BALL_MODEL_ID,
        imgsz=args.imgsz,
        conf=args.conf,
        weights_path=weights_path,
    )
    tracker = BallTracker()

    cap, fps, width, height = open_video(video)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or None
    print(f"video: {video.name}  {width}x{height}  {fps:.2f} fps"
          + (f"  {total} frames" if total else ""))
    print(f"model: {model_label}  imgsz={detector.imgsz}  conf={detector.conf}  stride={args.stride}  device={runtime.device}")

    # ---------------------------------------------------------------- pass 1
    # Run the detector + tracker only on the kept frames. Everything we need
    # later is a number, so no frame is stored here.
    tracked: dict[int, list[float]] = {}   # frame index -> [x, y]
    frames_with_detection = 0
    frame_index = 0
    started = time.time()

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if args.max_frames is not None and frame_index >= args.max_frames:
            break

        if frame_index % args.stride == 0:
            candidates = detector.detect(frame)
            if candidates:
                frames_with_detection += 1
            position = tracker.update(candidates)
            if position is not None:
                tracked[frame_index] = position

            if len(tracked) and len(tracked) % 50 == 0:
                done = frame_index + 1
                rate = done / max(time.time() - started, 1e-6)
                left = f"  ~{(total - done) / rate / 60:.1f} min left" if total else ""
                print(f"  frame {done}/{total or '?'}  tracked {len(tracked)}{left}")

        frame_index += 1

    cap.release()
    n_frames = frame_index
    detector.release()
    runtime.release()

    if n_frames == 0:
        raise SystemExit("No frames were read from the video.")

    # ------------------------------------------------------------ interpolate
    # Step 1: the stride-3 timeline. Holes up to `stride_gap` kept frames long
    # get a straight line between their neighbours.
    stride_frames = list(range(0, n_frames, args.stride))
    stride_positions = [tracked.get(i) for i in stride_frames]
    if args.reject_jumps:
        stride_positions = reject_impossible_jumps(stride_positions, max_jump_px=args.reject_jumps)
    filled_stride = fill_gaps(stride_positions, model_registry.BALL_INTERPOLATION_SETTINGS["stride_gap"])

    # Step 2: put those positions back on the full timeline, then fill the
    # 1-2 frame holes that stride sampling itself creates.
    positions: list[list[float] | None] = [None] * n_frames
    for slot, frame_no in enumerate(stride_frames):
        positions[frame_no] = filled_stride[slot]
    positions = fill_gaps(positions, model_registry.BALL_INTERPOLATION_SETTINGS["frame_gap"])

    frames_with_ball = sum(1 for p in positions if p is not None)
    detected_frames = len(tracked)
    interpolated_frames = frames_with_ball - detected_frames

    print(f"frames with a ball position: {frames_with_ball}/{n_frames} "
          f"({100.0 * frames_with_ball / n_frames:.1f}%)")
    print(f"  really tracked: {detected_frames}   filled by interpolation: {interpolated_frames}")
    print(f"  frames where the model found something: {frames_with_detection}")

    # ---------------------------------------------------------------- pass 2
    if not args.no_video:
        cap, _, _, _ = open_video(video)
        writer = cv2.VideoWriter(
            str(out_video), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height)
        )
        if not writer.isOpened():
            raise SystemExit(f"Cannot write video: {out_video}")

        trail: list[tuple[int, int]] = []
        frame_index = 0
        while frame_index < n_frames:
            ok, frame = cap.read()
            if not ok:
                break
            position = positions[frame_index]
            if position is not None:
                trail.append((int(position[0]), int(position[1])))
            trail = trail[-args.trail:]

            # Yellow trail = recent path, red circle = current position.
            for a, b in zip(trail, trail[1:]):
                cv2.line(frame, a, b, (0, 220, 255), 2)
            if position is not None:
                cv2.circle(frame, (int(position[0]), int(position[1])), 9, (0, 0, 255), 2)

            writer.write(frame)
            frame_index += 1

        writer.release()
        cap.release()
        print(f"saved video: {out_video}")

    # ------------------------------------------------------------------ json
    payload = {
        "video": str(video),
        "model": model_label,
        "imgsz": detector.imgsz,
        "conf": detector.conf,
        "stride": args.stride,
        "device": runtime.device,
        "frames": n_frames,
        "fps": fps,
        "width": width,
        "height": height,
        "frames_with_ball": frames_with_ball,
        "frames_tracked": detected_frames,
        "frames_interpolated": interpolated_frames,
        "frames_with_detection": frames_with_detection,
        # positions[i] = [x, y] or null. Tracked and interpolated points are
        # both in here; the counters above say how many of each.
        "positions": positions,
    }
    out_json.write_text(json.dumps(payload, indent=1))
    print(f"saved json: {out_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
