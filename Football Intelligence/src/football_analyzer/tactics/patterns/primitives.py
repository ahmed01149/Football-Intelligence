# ==========================================================================
# MODULE: tactics.patterns.primitives
# ==========================================================================
#
# PURPOSE:
#   Defines low-level reusable pattern tokens (pass, carry, overlap, press, switch, run).
#
# USED FOR / OUTPUT:
#   Input vocabulary for pattern rules and embeddings.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/events/event_timeline.py, src/football_analyzer/tactics/off_ball_runs.py
#
# USED BY (downstream modules):
#   src/football_analyzer/tactics/patterns/rule_templates.py,
#   src/football_analyzer/tactics/patterns/sequence_embeddings.py,
#   src/football_analyzer/training/train_tactical_patterns.py
#
# WHEN IT RUNS:
#   After event and movement reconstruction.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
