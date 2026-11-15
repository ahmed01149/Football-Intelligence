# ==========================================================================
# MODULE: events.substitution_detector
# ==========================================================================
#
# PURPOSE:
#   Maintains player-on-pitch intervals using roster input, OCR signals and track changes.
#
# USED FOR / OUTPUT:
#   Correct per-player minutes, formations and reports.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/identity/lineup_registry.py,
#   src/football_analyzer/ingest/scoreboard_reader.py
#
# USED BY (downstream modules):
#   src/football_analyzer/analytics/period_comparison.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   When substitution evidence appears.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
