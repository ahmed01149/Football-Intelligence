# ==========================================================================
# MODULE: tactics.dangerous_turnovers
# ==========================================================================
#
# PURPOSE:
#   Finds turnovers in vulnerable contexts and tracks ensuing threat over a time window.
#
# USED FOR / OUTPUT:
#   Candidate mistakes that gave opponents an advantage.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/turnover_recovery.py, src/football_analyzer/tactics/team_shape.py,
#   src/football_analyzer/analytics/xt_metrics.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/error_candidates.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   After turnover and spatial metrics.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
