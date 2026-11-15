# ==========================================================================
# MODULE: contracts.jobs
# ==========================================================================
#
# PURPOSE:
#   Defines job configuration, stage status, checkpoint, progress, and outputs.
#
# USED FOR / OUTPUT:
#   Coordinated resumable long-video runs.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/processing_profiles.py
#
# USED BY (downstream modules):
#   src/football_analyzer/ingest/metadata_resolver.py,
#   src/football_analyzer/storage/project_repository.py,
#   src/football_analyzer/storage/checkpoint_store.py, src/football_analyzer/pipeline/job_manager.py,
#   src/football_analyzer/desktop/session_state.py
#
# WHEN IT RUNS:
#   When desktop or CLI submits an analysis.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
