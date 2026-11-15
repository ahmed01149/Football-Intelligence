# ==========================================================================
# MODULE: analytics.xt_metrics
# ==========================================================================
#
# PURPOSE:
#   Computes zone-based expected-threat changes for completed passes and carries.
#
# USED FOR / OUTPUT:
#   Threat generation and advanced player/team charts.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/pass_detector.py, src/football_analyzer/events/carry_detector.py,
#   src/football_analyzer/calibration/field_geometry.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/dangerous_turnovers.py,
#   src/football_analyzer/tactics/patterns/outcome_evaluator.py,
#   src/football_analyzer/pipeline/stage_analytics.py
#
# WHEN IT RUNS:
#   After pitch-projected progressions; requires an xT value grid.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
