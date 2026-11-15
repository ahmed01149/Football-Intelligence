# Football Match Analyzer — Modular Graduation Project Scaffold

**Status:** Architecture and Python-file comment scaffold only; it does not yet perform inference, analysis, training, or video rendering.

This project layout separates a desktop application, a vision/AI engine, football event interpretation, descriptive and tactical analytics, reports and exported video, data collection, training, and evaluation.

- **257 Python files**, with explicit comments describing their purpose, outputs, dependencies/consumers, and execution stage.
- **Nine numbered model capabilities (M1–M9)**, plus optional calibrated statistical/research models.
- **Core vs optional/research flags** to avoid treating all theoretical features as immediately achievable.
- **No pretrained model files or football footage included.** Put future model files in `models/weights/` and set paths in your implementation.

## Where to start

Read `docs/EXECUTION_ORDER.md`, `docs/MODEL_INVENTORY.md`, `docs/FEATURE_TO_FILE_MAP.md`, and `docs/MODULE_INDEX.md`. The last file is a searchable inventory of every Python file. Open any `.py` file to see comments with its responsibility, collaborators and when it runs.

The **desktop GUI is designed as a PySide6-style module layout**, but no GUI toolkit is installed and you can substitute another toolkit. A local SQLite repository is assumed only as a sensible starting architecture. The model registry and weight-loading mechanisms are not implemented.

### Three important distinctions

- A **neural model** (M1–M9) performs a learned inference task.
- A **processing module** (e.g., `state/ball_control_estimator.py`) implements time-aware logic over model outputs.
- A **statistics/tactics module** (e.g., `analytics/passing_network.py`) consumes precomputed tracks/events and should not rerun a model.

### Scope warning

Not every theoretical metric is guaranteed recoverable from TV footage. Missing players, replays, camera cuts, unclear jersey numbers, and uncertain contacts must be treated explicitly. Advanced decisions, missed opportunities and 'mistakes' should be flagged as hypotheses, not objective facts.

### Folder responsibilities

- `models/` — learned inference adapters and optional risk/valuation models
- `ingest/`, `vision/`, `tracking/`, `identity/`, `calibration/` — perception foundation
- `state/`, `events/` — control, possession and timestamped football actions
- `analytics/` — player and team descriptive/advanced metrics
- `tactics/` — formation, space, strategy, pattern discovery and candidate tactical errors
- `reporting/`, `visualization/` — grounded text, diagrams, clips and exports
- `pipeline/`, `storage/` — staged execution, persistence, checkpoints and resource limits
- `desktop/` — user interface and asynchronous job controls
- `data_collection/`, `training/`, `evaluation/` — dataset preparation and evaluation
- `tests/` — proposed automated test cases (not implemented)

All Python files contain comments rather than placeholder algorithms. This is intentional: no nonexistent ML behavior is being presented as runnable code.
