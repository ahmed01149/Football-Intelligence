# Model inventory and true requirements

The M1–M9 identifiers describe **capabilities**, not necessarily nine independently trained `.pt` files. Some can share a backbone or be rule-based/third-party services. No weights ship in this scaffold.

| ID | Model wrapper | Purpose | Stage | Requirement |
|---|---|---|---|---|
| M1 | `models/vision/player_detector.py` | Player/person boxes | Vision | Core |
| M2 | `models/vision/ball_detector.py` | Ball candidates | Vision | Core |
| M3 | `models/vision/pitch_keypoint_detector.py` | Pitch correspondence keypoints | Vision | Core |
| M4 | `models/identity/team_classifier.py` | Team grouping/classification | Vision/identity | Core |
| M5 | `models/identity/player_reid.py` | Cross-shot appearance matching | Identity | Optional advanced |
| M6 | `models/identity/jersey_number_reader.py` | Jersey OCR | Identity | Optional advanced |
| M7 | `models/recognition/temporal_event_classifier.py` | Event hypotheses from sequences | Events | Optional advanced |
| M8 | `models/recognition/tactical_sequence_model.py` | Learned tactical sequences | Tactics | Research / optional |
| M9 | `models/language/report_llm.py` | Grounded narrative generation | Reporting | Optional advanced |

**Additional optional model wrappers:** `models/advanced/xg_model.py`, `xpass_model.py`, `possession_value_model.py`, `player_pose_model.py`, `ball_flight_model.py`.

**Not neural networks:** ByteTrack, homography, Kalman filtering, clustering, temporal state machines, many formation/pattern heuristics, pass counting, heatmaps, and graph analytics.

**Key full-match limitation:** Camera cuts and off-screen players create missing data. Always preserve `coverage` and `observed/estimated/inferred` labels. A model cannot reliably observe off-screen movement from a TV broadcast.
