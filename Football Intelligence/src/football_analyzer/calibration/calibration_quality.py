# ==========================================================================
# MODULE: calibration.calibration_quality
# ==========================================================================
#
# PURPOSE:
#   Scores whether pitch mapping is trustworthy and identifies invalid frames.
#
# USED FOR / OUTPUT:
#   Gate speed, distance and formation calculations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/contracts/confidence.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/visibility_coverage.py,
#   src/football_analyzer/pipeline/stage_geometry.py, src/football_analyzer/pipeline/quality_gate.py,
#   src/football_analyzer/evaluation/geometry_eval.py
#
# WHEN IT RUNS:
#   Every calibration refresh and before analytics.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
