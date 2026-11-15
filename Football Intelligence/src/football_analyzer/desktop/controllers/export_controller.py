# ==========================================================================
# MODULE: desktop.controllers.export_controller
# ==========================================================================
#
# PURPOSE:
#   Handles export options and sends clip/report creation to a worker.
#
# USED FOR / OUTPUT:
#   Export video and documents without freezing UI.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/pipeline/stage_export.py,
#   src/football_analyzer/desktop/workers/export_worker.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   When the user requests export.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
