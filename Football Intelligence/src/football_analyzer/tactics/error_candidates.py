# ==========================================================================
# MODULE: tactics.error_candidates
# ==========================================================================
#
# PURPOSE:
#   Collects objectively observed errors and context-dependent potential tactical mistakes.
#
# USED FOR / OUTPUT:
#   Generate reviewer-facing tactical incident candidates.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tactics/dangerous_turnovers.py,
#   src/football_analyzer/tactics/marking_analysis.py,
#   src/football_analyzer/tactics/pass_decisions.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/finding_builder.py,
#   src/football_analyzer/reporting/tactical_report.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   After event and spatial analysis.
#
# PRIORITY:
#   Research / optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
