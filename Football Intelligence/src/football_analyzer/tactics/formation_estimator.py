# ==========================================================================
# MODULE: tactics.formation_estimator
# ==========================================================================
#
# PURPOSE:
#   Estimates time-window formations in attack and defence from role-aware average locations.
#
# USED FOR / OUTPUT:
#   Formation changes and team-shape timelines.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tactics/player_roles.py,
#   src/football_analyzer/state/play_phase_segmenter.py,
#   src/football_analyzer/state/visibility_coverage.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/team_shape.py, src/football_analyzer/tactics/turning_points.py,
#   src/football_analyzer/visualization/tactical_overlays.py,
#   src/football_analyzer/visualization/timeline_chart.py,
#   src/football_analyzer/pipeline/stage_tactics.py,
#   src/football_analyzer/evaluation/tactical_eval.py
#
# WHEN IT RUNS:
#   After tracking and phase segmentation with sufficient coverage.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
