# ==========================================================================
# MODULE: data_collection.annotation_io
# ==========================================================================
#
# PURPOSE:
#   Imports/exports standard labels and converts formats for boxes, keypoints and temporal events.
#
# USED FOR / OUTPUT:
#   Connect labeling tools to training scripts.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/detections.py, src/football_analyzer/contracts/events.py
#
# USED BY (downstream modules):
#   src/football_analyzer/data_collection/active_learning.py,
#   src/football_analyzer/data_collection/quality_review.py,
#   src/football_analyzer/training/finetune_players.py,
#   src/football_analyzer/training/finetune_ball.py,
#   src/football_analyzer/training/finetune_pitch.py,
#   src/football_analyzer/training/train_temporal_events.py
#
# WHEN IT RUNS:
#   When annotations are created or converted.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
