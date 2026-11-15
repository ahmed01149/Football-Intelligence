# ==========================================================================
# MODULE: state.play_phase_segmenter
# ==========================================================================
#
# PURPOSE:
#   Segments in-play, stoppages, set pieces, attacking and defensive phases.
#
# USED FOR / OUTPUT:
#   Prevent analyzing out-of-play periods as active possessions.
#
# WORKS WITH (input / dependency modules):
#   src/football_analyzer/state/team_possession.py, src/football_analyzer/ingest/replay_detector.py
#
# USED BY (downstream modules):
#   src/football_analyzer/events/shot_detector.py,
#   src/football_analyzer/events/foul_card_detector.py,
#   src/football_analyzer/events/set_piece_detector.py,
#   src/football_analyzer/events/turnover_recovery.py,
#   src/football_analyzer/tactics/formation_estimator.py,
#   src/football_analyzer/tactics/build_up_analysis.py,
#   src/football_analyzer/tactics/defensive_blocks.py, src/football_analyzer/pipeline/stage_state.py
#
# WHEN IT RUNS:
#   After possession estimation and camera replay filtering.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
