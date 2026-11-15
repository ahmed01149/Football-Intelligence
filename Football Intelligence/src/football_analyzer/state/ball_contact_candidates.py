# ==========================================================================
# MODULE: state.ball_contact_candidates
# ==========================================================================
#
# PURPOSE:
#   Proposes foot/head/body contacts from trajectories, proximity, motion and optional pose cues.
#
# USED FOR / OUTPUT:
#   Provide candidate touches for football event interpretation.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/tracking/ball_tracker.py, src/football_analyzer/tracking/player_tracker.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/ball_control_estimator.py,
#   src/football_analyzer/events/pass_detector.py, src/football_analyzer/events/shot_detector.py,
#   src/football_analyzer/events/tackle_detector.py, src/football_analyzer/events/duel_detector.py,
#   src/football_analyzer/pipeline/stage_state.py
#
# WHEN IT RUNS:
#   After ball and player tracking.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# IMPORTANT NOTE:
#   Proximity alone does not prove contact.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
