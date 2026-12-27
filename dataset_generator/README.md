# Build the KiCad training dataset

[KiCad with OOMP](../boards/kicad_with_oomp/README.md) adds live component and project evidence, placement and routing exercises, and preference pairs to the frozen curriculum. Its launcher is [action_generate_kicad_with_oomp.bat](../action_generate_kicad_with_oomp.bat).

For the separate local fundamentals builder, disposable KiCad exercises and three-stage curriculum, see [KiCad fundamentals](fundamentals/README.md). Those commands can run without the mapped drive.

Double-click [action_generate_dataset.bat](../action_generate_dataset.bat) in the project root. Keep the mapped E drive available until the final verification finishes. The batch creates a new, timestamped directory below `E:\kicad_training`. Existing releases are left alone. There is no push, upload, KiCad edit or training run.

## Requirements

- Windows with the Python launcher and Python 3.12. First setup installs pinned direct dependencies in `data_not_in_git\dataset-env` and needs package access. The environment is reused until requirements change.
- This checkout with saved [schematic packages](../report/mcp_schematics.md), routing caches, normalized CAD and project definitions. A live MCP server, KiCad, GPU and model are unnecessary. The generator consumes OOMP Project MCP evidence, including the saved PDFs. It never refreshes or modifies that evidence.
- Allow several GB of free space for a full build. Use the printed progress to gauge time. A mapped share may be slower than local disk.

## Windows commands

```bat
action_generate_dataset.bat
action_generate_dataset.bat --limit 12 --output data_not_in_git\dataset-check --jobs 3
action_generate_dataset.bat --verify "E:\kicad_training\REPLACE_WITH_RELEASE_FOLDER"
```

The standard run uses two workers and a target cap of 18 per major task per board. Use `--jobs 1` for a lower memory footprint. The cap controls sampling, not the number of examples in each release. Limit applies after grouping. The generator first writes to a unique .building- directory, verifies PNGs, manifests, tool calls, geometry, source associations and checksums, then renames the directory. If interrupted, a partial directory stays separate and the next invocation starts a fresh build.

## How the pieces fit

1. The [source adapter](../boards/dataset/working.py) selects paired caches, verifies the source and asset hashes, groups shared repositories and CAD hashes transitively, removes duplicate pairs, and assigns families to approximately 80/10/10 train, validation and test splits. Designs without a matching schematic are excluded. Isolated sheets do not supply cross-domain or reconstruction evidence for schematics.
2. [Schematic tasks](schematic.py) and [PCB tasks](pcb.py) use saved KiCad values, pad and pin assignments, wire coordinates, tracks and vias. [Rendering](views.py) uses real sheet crops plus simplified copper and wire details. Missing elements are omitted during drawing. These tasks teach constrained reconstruction and tool use, not unconstrained circuit design.
3. [Conversations](protocol.py) include KiPilot-only menus and filtered synthetic observations. The handoff between schematic and board is by reference and pin, even when the net changes name. Supplied parts lists and precise task constraints may reveal design parameters intentionally. Correct answers use real source geometry. All mutation targets are dry runs.
4. [Packaging](package.py) writes seven independently selectable Parquet subsets with embedded images, a combined Hugging Face configuration, a dataset card, previews, source provenance and checksums. Open the release README for training instructions. No generic license is inferred. Before distributing the package, review the upstream repositories and applicable attribution and redistribution terms, including those for any imagery.

## Maintenance and tests

Use the environment created by the batch file. Run from the repository root.

```bat
data_not_in_git\dataset-env\Scripts\python.exe -m pytest -q tests\test_dataset_generator.py
data_not_in_git\dataset-env\Scripts\python.exe -m dataset_generator.audit
```

The test suite includes a real-board integration test with disposable output. The audit checks all eligible source pairs, task selection, tool calls and geometry in memory, substituting placeholders for rendered graphics. Run a small batch for actual rendering and local Hugging Face loading. Neither check confirms live KiPilot IPC, electrical continuity, ERC, DRC or model quality.

[KiPilot schemas](kipilot/tools.json) were captured from the local v0.4.0 Windows executable. The optional maintainer command `py -3.12 -m dataset_generator.capture` queries tools/list only, using the installed copy in data_not_in_git/kipilot-mcp/win64. It replaces the bundled snapshot and license. Review changes, update the recorded version and rerun tests before building against a different version.
