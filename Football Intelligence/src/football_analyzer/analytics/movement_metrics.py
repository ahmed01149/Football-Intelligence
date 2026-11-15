# ==========================================================================
# MODULE: analytics.movement_metrics
# ==========================================================================
#
# PURPOSE:
#   Calculates observed distance, speed, sprint episodes and position-zone dwell time.
#
# USED FOR / OUTPUT:
#   Physical and positional player summaries.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tracking/track_smoother.py,
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/state/visibility_coverage.py
#
# USED BY (downstream modules):
#   src/football_analyzer/analytics/player_statistics.py,
#   src/football_analyzer/pipeline/stage_analytics.py
#
# WHEN IT RUNS:
#   After smoothing, pitch calibration and visibility checks.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
