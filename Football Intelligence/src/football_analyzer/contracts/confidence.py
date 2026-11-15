# ==========================================================================
# MODULE: contracts.confidence
# ==========================================================================
#
# PURPOSE:
#   Defines confidence labels, missing-data reasons, and observed/estimated/inferred provenance.
#
# USED FOR / OUTPUT:
#   Prevent unknown off-screen facts from becoming fabricated statistics.
#
# WORKS WITH (input / dependency modules):
#   No direct Python-module dependency; standalone or uses library/config inputs.
#
# USED BY (downstream modules):
#   src/football_analyzer/config/thresholds.py, src/football_analyzer/tracking/occlusion_manager.py,
#   src/football_analyzer/calibration/calibration_quality.py,
#   src/football_analyzer/state/visibility_coverage.py,
#   src/football_analyzer/reporting/claim_validator.py
#
# WHEN IT RUNS:
#   Across all stages.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
