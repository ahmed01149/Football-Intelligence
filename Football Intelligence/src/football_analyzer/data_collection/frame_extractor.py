# ==========================================================================
# MODULE: data_collection.frame_extractor
# ==========================================================================
#
# PURPOSE:
#   Extracts labeled-candidate frames and short sequences from videos.
#
# USED FOR / OUTPUT:
#   Create player/ball/keypoint training samples.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/ingest/video_reader.py,
#   src/football_analyzer/data_collection/dataset_catalog.py
#
# USED BY (downstream modules):
#   Imported by application tooling or used through dynamic module discovery / direct UI tests.
#
# WHEN IT RUNS:
#   During dataset preparation, not normal inference.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
