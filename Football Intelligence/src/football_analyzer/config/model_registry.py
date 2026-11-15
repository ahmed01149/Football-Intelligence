# ==========================================================================
# MODULE: config.model_registry
# ==========================================================================
#
# PURPOSE:
#   Maps model IDs M1–M9 and optional models to weights, runtime, device, and versions.
#
# USED FOR / OUTPUT:
#   Select and audit model configurations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/paths.py
#
# USED BY (downstream modules):
#   src/football_analyzer/config/settings.py, src/football_analyzer/models/runtime.py,
#   src/football_analyzer/desktop/views/settings_view.py,
#   src/football_analyzer/training/export_models.py
#
# WHEN IT RUNS:
#   At model load and before a job.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
