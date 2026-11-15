# ==========================================================================
# MODULE: pipeline.quality_gate
# ==========================================================================
#
# PURPOSE:
#   Checks tracking/identity coverage, confidence, dropped frames, mapping error and report evidence.
#
# USED FOR / OUTPUT:
#   Mark unsupported stats as unavailable rather than inventing them.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/visibility_coverage.py,
#   src/football_analyzer/calibration/calibration_quality.py,
#   src/football_analyzer/reporting/claim_validator.py
#
# USED BY (downstream modules):
#   src/football_analyzer/pipeline/orchestrator.py
#
# WHEN IT RUNS:
#   Between major stages and before publishing.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
