# ==========================================================================
# MODULE: models.language.report_llm
# ==========================================================================
#
# PURPOSE:
#   M9 (optional): Calls or loads a language model with structured, cited evidence only.
#
# USED FOR / OUTPUT:
#   Write match and player descriptions without inventing events.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/models/runtime.py, src/football_analyzer/contracts/findings.py
#
# USED BY (downstream modules):
#   src/football_analyzer/reporting/narrative_generator.py
#
# WHEN IT RUNS:
#   In the reporting stage, after analytics pass validation.
#
# PRIORITY:
#   Optional advanced
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
