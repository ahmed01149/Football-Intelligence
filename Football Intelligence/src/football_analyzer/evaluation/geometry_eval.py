# ==========================================================================
# MODULE: evaluation.geometry_eval
# ==========================================================================
#
# PURPOSE:
#   Measures projected-coordinate error and calibration failure rate.
#
# USED FOR / OUTPUT:
#   Validate physical distance and tactical shape calculations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/calibration/calibration_quality.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   After pitch model/calibration changes.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
