# kicad_with_oomp

Double-click **generate_kicad_with_oomp.bat** in `E:\kicad_with_oomp`. The checkout also provides `action_generate_kicad_with_oomp.bat`. Run one builder at a time. Leave its window open. A heartbeat reports progress every 30 seconds while building. No training, API registration, publication or KiCad editor control occurs.

## Inputs

- The [component MCP](http://oompmcp.bv:8899/mcp) and [project MCP](http://oompprojectmcp.bv:8900/mcp) must be reachable from the generator computer for the first capture. Start each repository’s existing `action_start_server_mcp.bat` if needed. No running KiPilot instance, GPU, LLM or API key is required. KiPilot function definitions are frozen locally.
- The original KiCad Curriculum folder must be accessible at `E:\kicad_training\huggingface\oomp-kicad-curriculum` for the portable builder. Its SHA256SUMS digest starts with `801df2b8`. The repository launcher prefers its identical local copy. Use `--base PATH` to specify a different location for this exact release.
- The batch reuses the generator's Python environment on the project machine. Another Windows computer needs Python 3.12 with the py launcher and first-time dependency installation. Keep several GB free on both drives for the output and response cache.

## What the full run does

1. Read MCP tool schemas and both catalogue summaries. Enumerate the OOMP parts with pagination. Retain compact views of matches, pin data, ratings, assets, usage and unresolved evidence. Only a fixed list of read queries is issued. The project image tool may use derived caches.
2. Use the existing 910 board pairs and their frozen split assignments. Exclude stale PCB hashes and mismatched schematic hashes from corresponding exercises. Research up to eight matched parts and eight nets per board by default. Compare pin names, resolve board nets and distinguish planar graph measurements from electrical checks. Related-design searches exclude the target family and stay within the same split.
3. Construct up to 84 placement and 84 routing comparisons per eligible board. Two-pad reference geometries supply offsets. Saved tracks supply layer and width. Practice coordinates, obstacles and constraints are synthetic. The geometry scorer checks the stated envelope, exclusion and length criteria. It does not run ERC or DRC. The 40% preference sample uses two of every five proposal indices, skipping ambiguous geometry.
4. Preserve all 206,078 original examples and their split IDs, renaming KiPilot function names in calls and tool menus. Add six new supervised subsets. Actual counts depend on the available evidence. The generator deduplicates new prompts, excludes unsupported cases and reports coverage exceptions. It does not pad to a target count.
5. Validate schema, call pairing, candidate ranking and saved row counts. Write dataset cards, example images, split statistics and SHA-256 manifests. A finished run is named `release-<timestamp>` and contains `COMPLETE.json`. Ignore unfinished `building-*` directories.

## Outputs

| Folder | Contents |
| --- | --- |
| `sft` | Supervised Parquet, 15 task subsets, an aggregate view, image inputs, loader, cards and tool definitions |
| `preferences` | Separate chosen/rejected placement and routing records for preference training |
| `private` | Raw evidence.sqlite snapshot. Keep this local and outside any published dataset. |

Use `kipilot/dispatch.json` in each dataset to route the prefixed names to their underlying MCP server and function. Training inputs use `oomp__`, `oomp_project__` and `kipilot__`. New edit targets are previews only. Existing authorized practice saves remain in the original examples. Never replay generated calls blindly. Review source rights before uploading any material.

## Optional commands from the dataset folder

```bat
generate_kicad_with_oomp.bat --sample
generate_kicad_with_oomp.bat --cache "%LOCALAPPDATA%\OOMP\fresh-kicad-evidence.sqlite"
generate_kicad_with_oomp.bat --offline "E:\kicad_with_oomp\release-REPLACE\private\evidence.sqlite"
```

A sample contains four reference boards, selected catalogue lookups and a few rows from each original subset and split. It writes a separate `sample-*` folder. The offline command requires the same settings, original curriculum, snapshot and builder. Include `--sample` when replaying a sample. No calls to either MCP are permitted in offline mode.

## Recovery

By default captures are cached under `%LOCALAPPDATA%\OOMP\kicad_with_oomp`, keyed by settings, servers and the pinned source. Rerunning after a network failure rebuilds the files in a fresh folder while reusing saved replies. The local cache also records explicit tool errors. After an upstream correction, use `--cache` with a fresh filename to acquire a new snapshot. Keep the default output directory and existing releases separate from the cache.

## Developer commands

Run from the project root using the dataset Python environment. The installer creates a new builder and refuses to replace a differing installed file. The optional integration test uses a completed default sample and blocks network calls.

```powershell
python -m boards.kicad_with_oomp.install E:\kicad_with_oomp
$env:KICAD_OOMP_SAMPLE = 'E:\kicad_with_oomp\sample-REPLACE'
python -m pytest tests/test_kicad_with_oomp.py -q
```
