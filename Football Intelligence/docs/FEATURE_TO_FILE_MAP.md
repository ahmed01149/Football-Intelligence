# Feature-to-file map

The **model wrappers are not one model per statistic**. The files below represent the primary places to implement each feature. All depend on upstream detection/tracking/geometry and must preserve visibility/uncertainty information.

| Feature family | Main Python files | Model or special requirement |
|---|---|---|
| Player, ball and pitch detection | `models/vision/{player_detector,ball_detector,pitch_keypoint_detector}.py` | M1, M2, M3 |
| Team assignment and player identity | `models/identity/{team_classifier,player_reid,jersey_number_reader}.py`, `identity/player_identity_resolver.py` | M4; M5/M6 optional |
| Camera cuts, replays and match clock | `ingest/{camera_cut_detector,replay_detector,scoreboard_reader,clock_alignment}.py` | OCR may require an additional adapter |
| Tracking, speed and movement | `tracking/*`, `calibration/*`, `analytics/movement_metrics.py` | M1–M3 and geometry |
| Ball control / possession | `state/{ball_contact_candidates,ball_control_estimator,team_possession}.py`, `analytics/possession_metrics.py` | Rule-based, M7 optional |
| Pass counting, passer/receiver, pass networks | `events/pass_detector.py`, `analytics/{pass_metrics,passing_network}.py` | Ball-control events, canonical IDs |
| Carries, progressive passes and xT | `events/carry_detector.py`, `analytics/{pass_metrics,xt_metrics}.py` | Pitch projection and xT value table |
| Shots, goals and expected goals | `events/{shot_detector,goal_verifier}.py`, `analytics/{shot_metrics,xg_metrics}.py` | M7 optional; calibrated xG model optional |
| xA, xG chain and buildup | `events/pass_detector.py`, `analytics/{xg_metrics,shot_metrics,pass_metrics}.py` | Join shot-generating sequences; implement as formulas |
| Defensive actions, duels and pressing | `events/{tackle_detector,interception_detector,duel_detector}.py`, `analytics/{defensive_metrics,pressure_metrics}.py`, `tactics/pressing_analysis.py` | M7 useful; pressure rules |
| Cards, fouls and offsides | `events/{foul_card_detector,offside_review}.py` | Research/optional and human review |
| Corners, free kicks, throw-ins, penalties | `events/set_piece_detector.py`, `analytics/set_piece_metrics.py`, `tactics/set_piece_routines.py` | Rule/event recognition |
| Goalkeeper saves and distribution | `events/goalkeeper_event_detector.py`, `analytics/goalkeeper_metrics.py` | Shot trajectory and confirmed outcomes |
| Heatmaps, pass maps and shot maps | `analytics/heatmaps.py`, `visualization/{heatmap_renderer,pass_network_chart,shot_map}.py` | Derived from tracking/events |
| Formations and tactical positions | `tactics/{player_roles,formation_estimator,team_shape}.py` | Reliable multi-player coverage |
| Build-up, attack routes and defensive blocks | `tactics/{build_up_analysis,attack_routes,defensive_blocks}.py` | Event sequences and field zones |
| Counterattacks and transitions | `events/{turnover_recovery,transition_detector}.py`, `tactics/counterattack_analysis.py` | Possession phase machine |
| Space, marking and passing lanes | `tactics/{passing_lanes,pitch_control,free_space,marking_analysis,numerical_overloads}.py` | Ground-truth visibility essential |
| Off-ball runs, overlaps and underlaps | `tactics/off_ball_runs.py` | Tracking, roles and coverage |
| Recurring predefined tactics | `tactics/patterns/{primitives,rule_templates,pattern_catalog,outcome_evaluator}.py` | No new neural model needed initially |
| Discovered tactical patterns | `tactics/patterns/{sequence_embeddings,clustering}.py` | M8 optional research model |
| Risky turnovers and possible mistakes | `tactics/{dangerous_turnovers,error_candidates}.py` | Contextual, not definitive judgments |
| Missed passes and decisions | `tactics/{pass_options,pass_decisions}.py` | Optional xPass/value models; research |
| Match momentum and turning points | `analytics/period_comparison.py`, `tactics/turning_points.py` | Context-dependent trends |
| Annotated moments, tactics and video clips | `visualization/{event_annotations,tactical_overlays,space_overlay,clip_extractor,video_compositor}.py` | Event timestamps + ffmpeg |
| Match, player, team, tactical descriptions | `reporting/{finding_builder,evidence_index,claim_validator,narrative_generator,match_report,player_report,team_report,tactical_report}.py` | M9 optional, verified evidence required |
| Exports and desktop views | `reporting/{html_export,pdf_export,csv_export}.py`, `desktop/*` | GUI toolkit/export libraries chosen later |
| Model training and testing | `data_collection/*`, `training/*`, `evaluation/*`, `tests/*` | Offline work, not required during match playback |

**Any metric not directly observable (e.g., total distance traveled by an off-screen player) must have `unknown` intervals or explicitly state the estimate and its limitations.**
