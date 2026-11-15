# ==========================================================================
# MODULE: visualization.event_annotations
# ==========================================================================
#
# PURPOSE:
#   Renders event arrows, player halos, timestamps and threat labels.
#
# USED FOR / OUTPUT:
#   Annotated highlights for pass/shot/turnover events.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/event_timeline.py, src/football_analyzer/reporting/evidence_index.py
#
# USED BY (downstream modules):
#   src/football_analyzer/visualization/video_compositor.py,
#   src/football_analyzer/desktop/widgets/video_player.py
#
# WHEN IT RUNS:
#   When an event clip is selected.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
