# ==========================================================================
# MODULE: vision.frame_preprocessor
# ==========================================================================
#
# PURPOSE:
#   Resizes, tiles or crops video frames while preserving pixel-coordinate transforms.
#
# USED FOR / OUTPUT:
#   Improve ball and player detector performance.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/frame_sampler.py
#
# USED BY (downstream modules):
#   src/football_analyzer/pipeline/stage_vision.py
#
# WHEN IT RUNS:
#   Immediately before running M1–M3.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
