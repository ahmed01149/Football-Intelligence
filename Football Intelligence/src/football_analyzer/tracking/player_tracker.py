# ==========================================================================
# MODULE: tracking.player_tracker
# ==========================================================================
#
# PURPOSE:
#   Runs ByteTrack or equivalent on player boxes to produce short-term track IDs.
#
# USED FOR / OUTPUT:
#   Multi-object tracking within visible continuous camera shots.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/vision/bbox_postprocessor.py,
#   src/football_analyzer/models/vision/player_detector.py, src/football_analyzer/contracts/tracks.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tracking/track_smoother.py,
#   src/football_analyzer/tracking/occlusion_manager.py,
#   src/football_analyzer/tracking/track_stitcher.py,
#   src/football_analyzer/identity/team_assignment.py,
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/state/ball_contact_candidates.py,
#   src/football_analyzer/visualization/draw_detections.py,
#   src/football_analyzer/pipeline/stage_tracking.py,
#   src/football_analyzer/evaluation/tracking_eval.py
#
# WHEN IT RUNS:
#   Every selected frame after M1.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
