# ==========================================================================
# MODULE: ingest.scoreboard_reader
# ==========================================================================
#
# PURPOSE:
#   Extracts scoreboard text such as match clock, score and team abbreviations when readable.
#
# USED FOR / OUTPUT:
#   Provide match context, not ground truth for all events.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/frame_sampler.py
#
# USED BY (downstream modules):
#   src/football_analyzer/ingest/clock_alignment.py, src/football_analyzer/events/goal_verifier.py,
#   src/football_analyzer/events/substitution_detector.py
#
# WHEN IT RUNS:
#   Periodically during video processing.
#
# PRIORITY:
#   Optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# IMPORTANT NOTE:
#   May use a separate OCR engine; not M6 jersey OCR.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
