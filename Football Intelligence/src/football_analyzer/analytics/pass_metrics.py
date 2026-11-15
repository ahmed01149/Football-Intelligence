# ==========================================================================
# MODULE: analytics.pass_metrics
# ==========================================================================
#
# PURPOSE:
#   Calculates pass attempts, completion, direction, length, receivers and progression.
#
# USED FOR / OUTPUT:
#   Player/team passing tables.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/pass_detector.py,
#   src/football_analyzer/calibration/field_geometry.py
#
# USED BY (downstream modules):
#   src/football_analyzer/analytics/player_statistics.py,
#   src/football_analyzer/analytics/team_statistics.py,
#   src/football_analyzer/pipeline/stage_analytics.py
#
# WHEN IT RUNS:
#   After pass event extraction.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
