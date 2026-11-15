# ==========================================================================
# MODULE: models.vision.pitch_keypoint_detector
# ==========================================================================
#
# PURPOSE:
#   M3: Detects pitch lines, landmarks, or correspondence keypoints for calibration.
#
# USED FOR / OUTPUT:
#   Estimate frame-to-pitch transformations.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/runtime.py, src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/calibration/landmark_correspondence.py,
#   src/football_analyzer/pipeline/stage_vision.py, src/football_analyzer/training/finetune_pitch.py,
#   src/football_analyzer/evaluation/detection_eval.py
#
# WHEN IT RUNS:
#   On relevant frames or when the camera changes.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
