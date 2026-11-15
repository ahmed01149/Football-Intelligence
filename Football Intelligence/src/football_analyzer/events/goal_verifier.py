# ==========================================================================
# MODULE: events.goal_verifier
# ==========================================================================
#
# PURPOSE:
#   Validates goals using visible ball/goal evidence, scoreboard/context or reviewed match events.
#
# USED FOR / OUTPUT:
#   Avoid incorrectly reporting a shot as a goal.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/shot_detector.py, src/football_analyzer/ingest/scoreboard_reader.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/event_timeline.py, src/football_analyzer/analytics/shot_metrics.py,
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After shot candidates or score changes.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
