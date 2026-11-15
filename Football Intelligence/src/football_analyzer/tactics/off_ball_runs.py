# ==========================================================================
# MODULE: tactics.off_ball_runs
# ==========================================================================
#
# PURPOSE:
#   Classifies candidate overlap, underlap, support and in-behind runs from player trajectories.
#
# USED FOR / OUTPUT:
#   Off-ball movement analytics and animations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/state/team_possession.py, src/football_analyzer/tactics/player_roles.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/set_piece_routines.py,
#   src/football_analyzer/tactics/patterns/primitives.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   After positional history and possession are available.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
