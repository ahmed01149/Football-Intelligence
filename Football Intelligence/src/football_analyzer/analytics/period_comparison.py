# ==========================================================================
# MODULE: analytics.period_comparison
# ==========================================================================
#
# PURPOSE:
#   Compares intervals by half, match minute, score state and substitutions.
#
# USED FOR / OUTPUT:
#   Before/after change analysis and momentum charts.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/analytics/team_statistics.py,
#   src/football_analyzer/events/substitution_detector.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/turning_points.py,
#   src/football_analyzer/visualization/timeline_chart.py,
#   src/football_analyzer/pipeline/stage_analytics.py
#
# WHEN IT RUNS:
#   After team/player metrics are available.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
