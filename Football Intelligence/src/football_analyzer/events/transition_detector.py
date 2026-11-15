# ==========================================================================
# MODULE: events.transition_detector
# ==========================================================================
#
# PURPOSE:
#   Detects candidate fast attacks and rapid defence-to-attack state changes.
#
# USED FOR / OUTPUT:
#   Counterattack events and transition highlights.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/turnover_recovery.py,
#   src/football_analyzer/events/carry_detector.py, src/football_analyzer/events/pass_detector.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/counterattack_analysis.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After turnovers, progression and timestamps are available.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
