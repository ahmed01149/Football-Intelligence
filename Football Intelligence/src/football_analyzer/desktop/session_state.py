# ==========================================================================
# MODULE: desktop.session_state
# ==========================================================================
#
# PURPOSE:
#   Stores selected match, player, timestamp, tab, and active job references.
#
# USED FOR / OUTPUT:
#   Keep screens synchronized without copying analysis data.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/jobs.py
#
# USED BY (downstream modules):
#   src/football_analyzer/desktop/app.py, src/football_analyzer/desktop/views/processing_view.py
#
# WHEN IT RUNS:
#   Throughout a desktop session.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
