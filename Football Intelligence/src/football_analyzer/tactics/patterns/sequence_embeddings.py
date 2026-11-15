# ==========================================================================
# MODULE: tactics.patterns.sequence_embeddings
# ==========================================================================
#
# PURPOSE:
#   Creates comparable feature vectors for multi-player action sequences, optionally using M8.
#
# USED FOR / OUTPUT:
#   Search and discovery of tactically similar possessions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/tactics/patterns/primitives.py,
#   src/football_analyzer/models/recognition/tactical_sequence_model.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/patterns/clustering.py,
#   src/football_analyzer/pipeline/stage_tactics.py
#
# WHEN IT RUNS:
#   After sequence normalization.
#
# PRIORITY:
#   Research / optional
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
