# ==========================================================================
# MODULE: config.processing_profiles
# ==========================================================================
#
# PURPOSE:
#   Defines quick-preview, standard, and high-accuracy processing presets.
#
# USED FOR / OUTPUT:
#   Choose video sample rate and optional stages.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/config/thresholds.py
#
# USED BY (downstream modules):
#   src/football_analyzer/contracts/jobs.py, src/football_analyzer/ingest/frame_sampler.py,
#   src/football_analyzer/pipeline/resource_manager.py,
#   src/football_analyzer/desktop/views/import_match.py
#
# WHEN IT RUNS:
#   When a job is configured.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
