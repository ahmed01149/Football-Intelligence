# ==========================================================================
# MODULE: reporting.narrative_generator
# ==========================================================================
#
# PURPOSE:
#   Prompts M9 with evidence and organizes prose into match/team/player/tactical narratives.
#
# USED FOR / OUTPUT:
#   Produce descriptive reports without analyzing raw video directly.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/language/report_llm.py,
#   src/football_analyzer/reporting/evidence_index.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/match_report.py
#
# WHEN IT RUNS:
#   After evidence-indexed findings exist.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
