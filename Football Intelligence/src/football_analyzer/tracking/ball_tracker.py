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
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
