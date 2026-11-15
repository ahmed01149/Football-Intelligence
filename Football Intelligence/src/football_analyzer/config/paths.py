# ==========================================================================
# MODULE: config.paths
# ==========================================================================
#
# PURPOSE:
#   Resolves project, model, cache, video, database, and export directories.
#
# USED FOR / OUTPUT:
#   Consistent absolute paths across desktop and CLI.
#
# WORKS WITH (input / dependency modules):
#   No direct Python-module dependency; standalone or uses library/config inputs.
#
# USED BY (downstream modules):
#   src/football_analyzer/config/settings.py, src/football_analyzer/config/model_registry.py,
#   src/football_analyzer/storage/database.py, src/football_analyzer/storage/artifact_store.py,
#   src/football_analyzer/data_collection/dataset_catalog.py
#
# WHEN IT RUNS:
#   At startup and job creation.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
