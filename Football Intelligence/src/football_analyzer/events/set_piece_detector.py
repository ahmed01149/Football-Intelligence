# ==========================================================================
# MODULE: events.set_piece_detector
# ==========================================================================
#
# PURPOSE:
#   Classifies corner, free kick, throw-in, penalty and goal kick restarts.
#
# USED FOR / OUTPUT:
#   Set-piece counts and routine analysis.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/play_phase_segmenter.py,
#   src/football_analyzer/calibration/field_geometry.py
#
# USED BY (downstream modules):
#   src/football_analyzer/analytics/set_piece_metrics.py,
#   src/football_analyzer/tactics/set_piece_routines.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After stoppage and phase segmentation.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
