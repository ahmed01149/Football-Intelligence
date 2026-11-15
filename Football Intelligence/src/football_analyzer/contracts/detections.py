# ==========================================================================
# MODULE: contracts.detections
# ==========================================================================
#
# PURPOSE:
#   Defines Detection, BoundingBox, KeypointSet, confidence and visibility fields.
#
# USED FOR / OUTPUT:
#   Interchange format between model outputs and tracking.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/frames.py
#
# USED BY (downstream modules):
#   src/football_analyzer/contracts/tracks.py,
#   src/football_analyzer/models/vision/player_detector.py,
#   src/football_analyzer/models/vision/ball_detector.py,
#   src/football_analyzer/models/vision/pitch_keypoint_detector.py,
#   src/football_analyzer/vision/bbox_postprocessor.py,
#   src/football_analyzer/vision/ball_candidate_ranker.py,
#   src/football_analyzer/vision/player_cropper.py,
#   src/football_analyzer/data_collection/annotation_io.py
#
# WHEN IT RUNS:
#   After each vision inference.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
