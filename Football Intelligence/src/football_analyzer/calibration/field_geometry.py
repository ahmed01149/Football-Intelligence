# ==========================================================================
# MODULE: calibration.field_geometry
# ==========================================================================
#
# PURPOSE:
#   Defines field dimensions, zones, goals, half-spaces, and reference formations.
#
# USED FOR / OUTPUT:
#   Shared geometric coordinates and pitch partitions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/pitch.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/cross_detector.py,
#   src/football_analyzer/events/set_piece_detector.py,
#   src/football_analyzer/analytics/pass_metrics.py,
#   src/football_analyzer/analytics/territory_metrics.py,
#   src/football_analyzer/analytics/xt_metrics.py,
#   src/football_analyzer/visualization/pitch_board.py,
#   src/football_analyzer/visualization/heatmap_renderer.py
#
# WHEN IT RUNS:
#   Whenever an event/metric references a pitch zone.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
