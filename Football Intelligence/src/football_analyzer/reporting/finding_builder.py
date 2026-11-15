# ==========================================================================
# MODULE: reporting.finding_builder
# ==========================================================================
#
# PURPOSE:
#   Converts metrics and tactical incidents to structured evidence-linked findings.
#
# USED FOR / OUTPUT:
#   Prepare safe inputs to language generation and UI insight cards.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/analytics/team_statistics.py,
#   src/football_analyzer/analytics/player_statistics.py,
#   src/football_analyzer/tactics/error_candidates.py,
#   src/football_analyzer/tactics/patterns/outcome_evaluator.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/evidence_index.py,
#   src/football_analyzer/pipeline/stage_reports.py
#
# WHEN IT RUNS:
#   After analytics and tactics are complete.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
