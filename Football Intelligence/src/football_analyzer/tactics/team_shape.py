# ==========================================================================
# MODULE: tactics.team_shape
# ==========================================================================
#
# PURPOSE:
#   Calculates team width, depth, line spacing, centroids and compactness.
#
# USED FOR / OUTPUT:
#   Structural comparisons during attack and defence.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/tactics/formation_estimator.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/free_space.py, src/football_analyzer/tactics/defensive_blocks.py,
#   src/football_analyzer/tactics/dangerous_turnovers.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   On calibrated position windows.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
