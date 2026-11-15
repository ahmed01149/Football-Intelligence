# ==========================================================================
# MODULE: events.turnover_recovery
# ==========================================================================
#
# PURPOSE:
#   Derives turnovers, recoveries, and failed possessions from possession transitions.
#
# USED FOR / OUTPUT:
#   Counterpressing, dangerous turnovers and recovery metrics.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/team_possession.py,
#   src/football_analyzer/state/play_phase_segmenter.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/transition_detector.py,
#   src/football_analyzer/events/event_timeline.py,
#   src/football_analyzer/analytics/defensive_metrics.py,
#   src/football_analyzer/analytics/pressure_metrics.py,
#   src/football_analyzer/tactics/pressing_analysis.py,
#   src/football_analyzer/tactics/dangerous_turnovers.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After possession segmentation.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
