# ==========================================================================
# MODULE: ingest.camera_cut_detector
# ==========================================================================
#
# PURPOSE:
#   Detects hard cuts, angle changes, and returns shot-segment boundaries.
#
# USED FOR / OUTPUT:
#   Prevent invalid cross-shot tracking assumptions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/frames.py
#
# USED BY (downstream modules):
#   src/football_analyzer/ingest/replay_detector.py,
#   src/football_analyzer/tracking/occlusion_manager.py,
#   src/football_analyzer/calibration/camera_motion.py,
#   src/football_analyzer/pipeline/stage_ingest.py
#
# WHEN IT RUNS:
#   When sampled frames arrive.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
