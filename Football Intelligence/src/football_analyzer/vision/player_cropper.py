# ==========================================================================
# MODULE: vision.player_cropper
# ==========================================================================
#
# PURPOSE:
#   Extracts corrected player crops for team, re-ID and jersey models.
#
# USED FOR / OUTPUT:
#   Avoid redundant crop logic across M4–M6.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/vision/player_detector.py,
#   src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/identity/team_assignment.py,
#   src/football_analyzer/identity/jersey_evidence.py
#
# WHEN IT RUNS:
#   After player detection.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
