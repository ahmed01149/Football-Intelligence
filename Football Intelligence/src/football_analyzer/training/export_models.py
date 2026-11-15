# ==========================================================================
# MODULE: training.export_models
# ==========================================================================
#
# PURPOSE:
#   Exports supported model versions to suitable inference formats and updates registry.
#
# USED FOR / OUTPUT:
#   Reproducible deployment/performance.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/model_registry.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   After training and validation.
#
# PRIORITY:
#   Optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
