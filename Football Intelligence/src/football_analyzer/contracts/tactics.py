# ==========================================================================
# MODULE: contracts.tactics
# ==========================================================================
#
# PURPOSE:
#   Defines formation intervals, tactical phases, pattern instances and spatial observations.
#
# USED FOR / OUTPUT:
#   Store tactical conclusions independently of visual output.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/events.py, src/football_analyzer/contracts/pitch.py
#
# USED BY (downstream modules):
#   src/football_analyzer/contracts/findings.py,
#   src/football_analyzer/models/recognition/tactical_sequence_model.py,
#   src/football_analyzer/storage/analytics_repository.py
#
# WHEN IT RUNS:
#   During tactical analysis.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
