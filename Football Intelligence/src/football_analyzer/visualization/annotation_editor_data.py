# ==========================================================================
# MODULE: visualization.annotation_editor_data
# ==========================================================================
#
# PURPOSE:
#   Stores user-adjusted arrows, markers and polygons separately from inferred data.
#
# USED FOR / OUTPUT:
#   Allow editing annotations without overwriting source analysis.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/findings.py,
#   src/football_analyzer/visualization/tactical_overlays.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   When a user edits a tactical clip.
#
# PRIORITY:
#   Optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
