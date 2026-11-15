# ==========================================================================
# MODULE: visualization.tactical_overlays
# ==========================================================================
#
# PURPOSE:
#   Draws formations, defensive lines, marked players, overloads and passing lanes.
#
# USED FOR / OUTPUT:
#   Explain tactics visually on frozen video frames.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tactics/formation_estimator.py,
#   src/football_analyzer/tactics/marking_analysis.py,
#   src/football_analyzer/tactics/numerical_overloads.py,
#   src/football_analyzer/tactics/passing_lanes.py
#
# USED BY (downstream modules):
#   src/football_analyzer/visualization/video_compositor.py,
#   src/football_analyzer/visualization/annotation_editor_data.py,
#   src/football_analyzer/desktop/widgets/video_player.py
#
# WHEN IT RUNS:
#   When rendering a reviewed tactical finding.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
