# ==========================================================================
# MODULE: evaluation.tactical_eval
# ==========================================================================
#
# PURPOSE:
#   Compares inferred formations, spaces and patterns with labeled expert examples.
#
# USED FOR / OUTPUT:
#   Measure tactical feature usefulness and limits.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tactics/formation_estimator.py,
#   src/football_analyzer/tactics/patterns/pattern_catalog.py,
#   src/football_analyzer/tactics/free_space.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   After tactical algorithm/model updates.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
