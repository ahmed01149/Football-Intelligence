# ==========================================================================
# MODULE: desktop.workers.export_worker
# ==========================================================================
#
# PURPOSE:
#   Runs video/report rendering outside the GUI event loop.
#
# USED FOR / OUTPUT:
#   Keep GUI responsive during exports.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/pipeline/stage_export.py
#
# USED BY (downstream modules):
#   src/football_analyzer/desktop/controllers/export_controller.py
#
# WHEN IT RUNS:
#   When started by export controller.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
