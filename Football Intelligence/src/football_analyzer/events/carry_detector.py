# ==========================================================================
# MODULE: events.carry_detector
# ==========================================================================
#
# PURPOSE:
#   Finds ball advancement by a controlling player across successive pitch positions.
#
# USED FOR / OUTPUT:
#   Carries, progression, carry maps and xT.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/ball_control_estimator.py,
#   src/football_analyzer/calibration/pitch_projector.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/dribble_detector.py,
#   src/football_analyzer/events/transition_detector.py,
#   src/football_analyzer/analytics/territory_metrics.py,
#   src/football_analyzer/analytics/xt_metrics.py,
#   src/football_analyzer/tactics/build_up_analysis.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After ball control and projection.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
