# ==========================================================================
# MODULE: vision.bbox_postprocessor
# ==========================================================================
#
# PURPOSE:
#   Filters invalid boxes, duplicates, wrong classes and low-confidence detections.
#
# USED FOR / OUTPUT:
#   Produce clean tracking inputs.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tracking/player_tracker.py
#
# WHEN IT RUNS:
#   Immediately after M1/M2.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
