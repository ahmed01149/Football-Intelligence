# ==========================================================================
# MODULE: identity.lineup_registry
# ==========================================================================
#
# PURPOSE:
#   Maintains starting XI, substitutions and mapping from canonical player IDs to user-provided
#   names.
#
# USED FOR / OUTPUT:
#   Correct labeling of statistics and reports.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/metadata_resolver.py,
#   src/football_analyzer/identity/player_identity_resolver.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/goalkeeper_event_detector.py,
#   src/football_analyzer/events/substitution_detector.py,
#   src/football_analyzer/analytics/player_statistics.py,
#   src/football_analyzer/tactics/player_roles.py
#
# WHEN IT RUNS:
#   Before and throughout match analysis.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
