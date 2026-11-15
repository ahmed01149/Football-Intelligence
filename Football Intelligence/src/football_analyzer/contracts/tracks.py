# ==========================================================================
# MODULE: contracts.tracks
# ==========================================================================
#
# PURPOSE:
#   Defines PlayerTrack, BallTrack and tracked-position records with unknown/occluded flags.
#
# USED FOR / OUTPUT:
#   Distinguish temporary track IDs from persistent player identities.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/detections.py
#
# USED BY (downstream modules):
#   src/football_analyzer/contracts/identities.py, src/football_analyzer/contracts/possession.py,
#   src/football_analyzer/models/advanced/ball_flight_model.py,
#   src/football_analyzer/tracking/player_tracker.py, src/football_analyzer/tracking/ball_tracker.py,
#   src/football_analyzer/storage/tracking_repository.py
#
# WHEN IT RUNS:
#   Throughout tracking and downstream analytics.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
