# ==========================================================================
# MODULE: models.vision.player_detector
# ==========================================================================
#
# PURPOSE:
#   M1: Runs player/person detection and returns boxes and class/confidence scores.
#
# USED FOR / OUTPUT:
#   Track outfield players, goalkeepers, and optionally referees.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/runtime.py, src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/vision/player_cropper.py, src/football_analyzer/tracking/player_tracker.py,
#   src/football_analyzer/pipeline/stage_vision.py,
#   src/football_analyzer/data_collection/active_learning.py,
#   src/football_analyzer/training/finetune_players.py,
#   src/football_analyzer/evaluation/detection_eval.py
#
# WHEN IT RUNS:
#   On selected video frames in stage 1.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
