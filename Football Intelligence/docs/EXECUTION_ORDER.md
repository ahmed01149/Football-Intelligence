# Ordered execution plan

This is a **code-structure scaffold**, not a finished runnable application.

1. **Preparation** — `ingest/*`: inspect video, frame timestamps, shots and replays; accept lineup metadata.
2. **Vision (M1–M4)** — `pipeline/stage_vision.py`: player boxes, ball candidates, pitch keypoints and team features.
3. **Tracking / geometry** — `pipeline/stage_tracking.py` + `stage_geometry.py`: tracklets, persistent identities, homography, coordinate quality, visibility coverage.
4. **Ball state / events** — `stage_state.py` + `stage_events.py`: ball contacts, possession, passes, shots, turnovers and other events. M7 optional.
5. **Statistics** — `stage_analytics.py`: player/team metrics, shot and pass maps, xG/xT only if appropriate models/tables are available.
6. **Tactical analytics** — `stage_tactics.py`: formations, pressing, spaces, patterns, risk. M8 optional.
7. **Evidence-first reports** — `stage_reports.py`: reliable findings and text. M9 optional; validate evidence.
8. **Export and GUI** — `stage_export.py`: MP4 clips, HTML/PDF/CSV; `desktop/*` presents stored results.

## Core architecture principles

- Run expensive detection once per video segment; save tracking and event outputs for repeated analytics.
- Use stable **player IDs** separately from **temporary track IDs**.
- Never treat 'closest player to ball' as certain possession, or player disappearance as distance traveled.
- Replays can duplicate events; frame time and match time are different concepts.
- Use a shared typed contract so event and analytics modules do not import detectors.
- Record optional-model version, input coverage, confidence and provenance for every derived claim.
- Run long videos in batches; checkpoint so interrupted jobs can resume without double-counting.
- For early demos, select wide-angle footage and a subset of well-validated features.

## Suggested initial implementation order

1. `ingest/video_reader.py`, `models/vision/*`, `tracking/player_tracker.py`, `tracking/ball_tracker.py`.
2. `calibration/*`, `identity/team_assignment.py`, `state/visibility_coverage.py`.
3. `state/ball_control_estimator.py`, `state/team_possession.py`, `events/pass_detector.py`.
4. `analytics/pass_metrics.py`, `analytics/passing_network.py`, `analytics/heatmaps.py`.
5. `events/shot_detector.py`, `tactics/formation_estimator.py`, simple `tactics/patterns/rule_templates.py`.
6. Clip and report UI, then expand to advanced features and additional models.
