# ==========================================================================
# MODULE: calibration.pitch_projector
# ==========================================================================
#
# PURPOSE:
#   Projects player foot-points and ground-plane ball positions onto the 2D field.
#
# USED FOR / OUTPUT:
#   Provide geometry usable by all statistics.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/homography_estimator.py,
#   src/football_analyzer/tracking/player_tracker.py, src/football_analyzer/tracking/ball_tracker.py
#
# USED BY (downstream modules):
#   src/football_analyzer/calibration/calibration_quality.py,
#   src/football_analyzer/state/ball_contact_candidates.py,
#   src/football_analyzer/state/pressure_estimator.py,
#   src/football_analyzer/events/carry_detector.py, src/football_analyzer/events/offside_review.py,
#   src/football_analyzer/analytics/movement_metrics.py, src/football_analyzer/analytics/heatmaps.py,
#   src/football_analyzer/tactics/player_roles.py, src/football_analyzer/tactics/team_shape.py,
#   src/football_analyzer/tactics/passing_lanes.py, src/football_analyzer/tactics/pitch_control.py,
#   src/football_analyzer/tactics/marking_analysis.py, ... (+6 more)
#
# WHEN IT RUNS:
#   After homography and tracking; ball airborne cases flagged.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
