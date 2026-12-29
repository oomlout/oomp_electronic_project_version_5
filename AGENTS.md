# Working on electronic projects

For board ingestion, follow [source intake](boards/ingestion/source_check/README.md) first. Check live ownership, reuse pinned inputs, install each new source definition, run the quick offline check and move on. Record problems for later repair. Stop before conversion and matching unless production was explicitly requested. Leave paused build workers and their stop flags alone.

An ADDED repository has definitions only. An ingested board has verified original sources and a live definition. Reserve complete for a later pass that verifies normalized CAD, matches, presentation, documentation and applicable MCP assets. See [the ingestion runbook](boards/ingestion/README.md) and [queue procedure](kicad_agents/PROJECT_IMPORT_AGENT.md) for the corresponding phases.

Read [README_AI.md](README_AI.md) for the module map, evidence rules and local commands. Use one folder per board under [config/part_details](config/part_details/README.md). Read the board's `working.yaml` and source manifest before editing it. Keep authored YAML above the generated CAD marker.

Put new capabilities in focused folders under `boards/` with a `working.py` entry point. Keep the existing command names as thin adapters. Preserve public board IDs, relative source paths and original CAD bytes. Treat the electronics checkout as a read-only dependency.

Keep a concise `README.md` and a reproducible `README_AI.md` at the repository root and in each published board. Link to the available normalized files. Preserve manual material outside generated sections. For a single local build run `make.bat <id>`. For saved CAD use `action_generate_board_assets.bat <id>`. Check the generated YAML, source hashes and page previews before reporting completion. Some legacy batch actions automatically commit and push batches of boards.
