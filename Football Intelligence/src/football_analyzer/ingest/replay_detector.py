# ==========================================================================
# MODULE: ingest.replay_detector
# ==========================================================================
#
# PURPOSE:
#   Flags replay sequences, slow-motion segments and non-live content.
#
# USED FOR / OUTPUT:
#   Avoid double-counting a goal or shot shown in a replay.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/camera_cut_detector.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/play_phase_segmenter.py,
#   src/football_analyzer/pipeline/stage_ingest.py
#
# WHEN IT RUNS:
#   Before event aggregation.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
