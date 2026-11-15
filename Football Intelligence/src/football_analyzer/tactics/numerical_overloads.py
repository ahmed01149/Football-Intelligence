# ==========================================================================
# MODULE: tactics.numerical_overloads
# ==========================================================================
#
# PURPOSE:
#   Counts local attackers/defenders to flag 2v1, 3v2 and other advantages.
#
# USED FOR / OUTPUT:
#   Show overloads during attacks and transitions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/identity/team_assignment.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/counterattack_analysis.py,
#   src/football_analyzer/visualization/tactical_overlays.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   On calibrated multi-player states.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
