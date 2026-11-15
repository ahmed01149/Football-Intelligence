# ==========================================================================
# MODULE: state.team_possession
# ==========================================================================
#
# PURPOSE:
#   Converts player control into team possession segments with contested/unknown intervals.
#
# USED FOR / OUTPUT:
#   Accurate time-based possession and turnovers.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/ball_control_estimator.py,
#   src/football_analyzer/contracts/possession.py
#
# USED BY (downstream modules):
#   src/football_analyzer/state/play_phase_segmenter.py,
#   src/football_analyzer/state/action_sequences.py, src/football_analyzer/events/pass_detector.py,
#   src/football_analyzer/events/tackle_detector.py,
#   src/football_analyzer/events/interception_detector.py,
#   src/football_analyzer/events/turnover_recovery.py,
#   src/football_analyzer/analytics/possession_metrics.py,
#   src/football_analyzer/tactics/off_ball_runs.py, src/football_analyzer/pipeline/stage_state.py
#
# WHEN IT RUNS:
#   After ball controller estimates.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
