# ==========================================================================
# MODULE: ingest.video_reader
# ==========================================================================
#
# PURPOSE:
#   Streams frames and timestamps without loading the entire 90-minute match into RAM.
#
# USED FOR / OUTPUT:
#   Provide frames to the vision pipeline.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/video_probe.py, src/football_analyzer/contracts/frames.py
#
# USED BY (downstream modules):
#   src/football_analyzer/ingest/frame_sampler.py,
#   src/football_analyzer/data_collection/frame_extractor.py
#
# WHEN IT RUNS:
#   Continuously during stage 1.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
