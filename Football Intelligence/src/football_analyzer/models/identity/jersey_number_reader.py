# ==========================================================================
# MODULE: models.identity.jersey_number_reader
# ==========================================================================
#
# PURPOSE:
#   M6 (optional): Reads jersey numbers from suitable player crops using OCR.
#
# USED FOR / OUTPUT:
#   Help map visual tracks to actual squad members.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/runtime.py, src/football_analyzer/contracts/identities.py
#
# USED BY (downstream modules):
#   src/football_analyzer/identity/jersey_evidence.py,
#   src/football_analyzer/training/finetune_identity.py
#
# WHEN IT RUNS:
#   On sufficiently large and sharp jersey crops.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
