# ==========================================================================
# MODULE: ingest.video_probe
# ==========================================================================
#
# PURPOSE:
#   Reads codecs, length, FPS, size, frame timing and stream metadata using ffprobe or equivalent.
#
# USED FOR / OUTPUT:
#   Validate a full-match video and plan decoding.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/frames.py
#
# USED BY (downstream modules):
#   src/football_analyzer/ingest/video_reader.py, src/football_analyzer/ingest/clock_alignment.py,
#   src/football_analyzer/visualization/clip_extractor.py,
#   src/football_analyzer/pipeline/stage_ingest.py,
#   src/football_analyzer/desktop/controllers/import_controller.py
#
# WHEN IT RUNS:
#   Once per upload.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
