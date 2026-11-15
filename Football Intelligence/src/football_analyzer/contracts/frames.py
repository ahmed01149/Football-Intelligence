# ==========================================================================
# MODULE: contracts.frames
# ==========================================================================
#
# PURPOSE:
#   Defines VideoFrame, FrameTimestamp, and camera-shot boundary records.
#
# USED FOR / OUTPUT:
#   Timestamp-aligned decoded frame metadata.
#
# WORKS WITH (input / dependency modules):
#   No direct Python-module dependency; standalone or uses library/config inputs.
#
# USED BY (downstream modules):
#   src/football_analyzer/__init__.py, src/football_analyzer/contracts/detections.py,
#   src/football_analyzer/contracts/pitch.py, src/football_analyzer/ingest/video_probe.py,
#   src/football_analyzer/ingest/video_reader.py, src/football_analyzer/ingest/camera_cut_detector.py
#
# WHEN IT RUNS:
#   Created by video ingestion and consumed during vision stages.
#
# PRIORITY:
#   Core
#
# IMPLEMENTATION STATUS:
#   PLANNED SCAFFOLD ONLY; no algorithm, model weights, GUI or trained model is included.
#
# TODO: Implement this module using the contracts named above. Add unit tests,
#       confidence/coverage reporting, and explicit handling of missing broadcast data.
