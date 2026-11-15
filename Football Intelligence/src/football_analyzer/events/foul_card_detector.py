# ==========================================================================
# MODULE: events.foul_card_detector
# ==========================================================================
#
# PURPOSE:
#   Flags likely fouls/cards using game stoppages, referee cues, and optional external annotations.
#
# USED FOR / OUTPUT:
#   Foul and discipline timeline with manual review.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/duel_detector.py,
#   src/football_analyzer/state/play_phase_segmenter.py
#
# USED BY (downstream modules):
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After contact events and stoppage detection.
#
# PRIORITY:
#   Research / optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# IMPORTANT NOTE:
#   Referee decisions cannot be reliably inferred from positions alone.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
