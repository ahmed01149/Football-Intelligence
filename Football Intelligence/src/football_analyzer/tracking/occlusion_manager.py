# ==========================================================================
# MODULE: tracking.occlusion_manager
# ==========================================================================
#
# PURPOSE:
#   Tracks visibility gaps and prevents guessing unseen movements as observations.
#
# USED FOR / OUTPUT:
#   Preserve confidence and mark unknown intervals.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tracking/player_tracker.py,
#   src/football_analyzer/ingest/camera_cut_detector.py,
#   src/football_analyzer/contracts/confidence.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/visibility_coverage.py
#
# WHEN IT RUNS:
#   During and after tracking.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
