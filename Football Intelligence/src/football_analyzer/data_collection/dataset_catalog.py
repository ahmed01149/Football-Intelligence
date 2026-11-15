# ==========================================================================
# MODULE: data_collection.dataset_catalog
# ==========================================================================
#
# PURPOSE:
#   Indexes datasets, annotation source, licenses and match/video split metadata.
#
# USED FOR / OUTPUT:
#   Track data provenance and allowed reuse.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/paths.py
#
# USED BY (downstream modules):
#   src/football_analyzer/data_collection/frame_extractor.py,
#   src/football_analyzer/data_collection/dataset_split.py
#
# WHEN IT RUNS:
#   When collecting or importing training data.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
