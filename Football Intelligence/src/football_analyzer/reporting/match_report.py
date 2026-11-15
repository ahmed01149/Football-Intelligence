# ==========================================================================
# MODULE: reporting.match_report
# ==========================================================================
#
# PURPOSE:
#   Builds match overview, key moments, phases, and principal tactical findings.
#
# USED FOR / OUTPUT:
#   Main exported and desktop match report.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/analytics/match_summary.py,
#   src/football_analyzer/reporting/narrative_generator.py,
#   src/football_analyzer/reporting/claim_validator.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/html_export.py, src/football_analyzer/pipeline/stage_reports.py,
#   src/football_analyzer/desktop/views/report_view.py,
#   src/football_analyzer/evaluation/report_audit.py
#
# WHEN IT RUNS:
#   After analytics, evidence and optional narrative generation.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
