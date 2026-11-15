# ==========================================================================
# MODULE: state.ball_control_estimator
# ==========================================================================
#
# PURPOSE:
#   Estimates which player has controlled possession, loose-ball states, and uncertainty.
#
# USED FOR / OUTPUT:
#   Upstream for passes, carries, interceptions and possession.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/ball_contact_candidates.py,
#   src/football_analyzer/identity/team_assignment.py, src/football_analyzer/contracts/possession.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/team_possession.py, src/football_analyzer/events/pass_detector.py,
#   src/football_analyzer/events/carry_detector.py, src/football_analyzer/tactics/pass_options.py,
#   src/football_analyzer/pipeline/stage_state.py, src/football_analyzer/tests/test_ball_control.py
#
# WHEN IT RUNS:
#   Over windows of tracked frames, before event detection.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
