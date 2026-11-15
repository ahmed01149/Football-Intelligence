# ==========================================================================
# MODULE: contracts.events
# ==========================================================================
#
# PURPOSE:
#   Defines typed timestamped events (pass, shot, tackle, interception, etc.), participants and
#   outcomes.
#
# USED FOR / OUTPUT:
#   Single source of truth for football events.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/contracts/possession.py, src/football_analyzer/contracts/pitch.py
#
# USED BY (downstream modules):
#   src/football_analyzer/contracts/statistics.py, src/football_analyzer/contracts/tactics.py,
#   src/football_analyzer/contracts/findings.py,
#   src/football_analyzer/models/recognition/temporal_event_classifier.py,
#   src/football_analyzer/models/advanced/xg_model.py,
#   src/football_analyzer/models/advanced/xpass_model.py,
#   src/football_analyzer/models/advanced/possession_value_model.py,
#   src/football_analyzer/state/action_sequences.py, src/football_analyzer/events/event_fusion.py,
#   src/football_analyzer/storage/event_repository.py,
#   src/football_analyzer/data_collection/annotation_io.py
#
# WHEN IT RUNS:
#   As event detectors produce candidate and confirmed events.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
