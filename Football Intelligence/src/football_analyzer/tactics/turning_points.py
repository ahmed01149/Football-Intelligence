# ==========================================================================
# MODULE: tactics.turning_points
# ==========================================================================
#
# PURPOSE:
#   Finds shifts in attacking threat, formation or team strategy and links to timestamped evidence.
#
# USED FOR / OUTPUT:
#   Match momentum and turning-point narratives.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/analytics/period_comparison.py,
#   src/football_analyzer/tactics/formation_estimator.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/tactical_report.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   After period, formation and tactical metrics.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
