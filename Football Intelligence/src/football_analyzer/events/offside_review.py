# ==========================================================================
# MODULE: events.offside_review
# ==========================================================================
#
# PURPOSE:
#   Creates offside candidates from passing time and relevant defender/attacker locations.
#
# USED FOR / OUTPUT:
#   Human-review overlay, not authoritative refereeing decisions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/pass_detector.py,
#   src/football_analyzer/calibration/pitch_projector.py,
#   src/football_analyzer/state/visibility_coverage.py
#
# USED BY (downstream modules):
#   src/football_analyzer/pipeline/stage_events.py
#
# WHEN IT RUNS:
#   After pass event timestamps and calibrated player coordinates.
#
# PRIORITY:
#   Research / optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
