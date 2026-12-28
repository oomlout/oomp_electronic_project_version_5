# Functional blocks

[Browse functions and numbered examples](../../parts/functional_block/README.md) · [Rebuild and verify](examples/README.md). The ten-board pilot library below retains source identities for regression checks.

Find a design by function in the [local parts library](../../functional_block_parts/README.md). The [ten-board collection](../../report/functional_blocks/README.md) pairs schematic excerpts with routed boards. These AI-assisted interpretations are for design research. Verify hardware, component ratings and jumper states separately.

## Rebuild

Run from the project root in PowerShell with the existing project virtual environment. The survey reads all boards. The rest of the commands cover the five pilots and the five [Wave A projects](../../config/functional_blocks/wave_a.yaml).

```powershell
.\.venv\Scripts\python.exe -m boards.functional_blocks.survey.working
.\.venv\Scripts\python.exe -m boards.functional_blocks.working
.\.venv\Scripts\python.exe -m boards.functional_blocks.working --check
.\.venv\Scripts\python.exe -m pytest -q tests/test_functional_blocks.py
.\.venv\Scripts\python.exe -m boards.functional_blocks.package.working
```

The survey reads BOMs, saved schematic symbols, pad assignments in the schematic and routing summaries, plus geometry from `build/mcp/catalog.json`. It requires a complete local MCP index. No downloads, source conversion, model inference service, Git operations or 3D rendering are required. The build reads original board manifests and cached KiCad artifacts. It rejects a stale hash or missing input instead of repairing it. The atlas and electronics library remain separate.

The default build compares the ten inputs and drawing recipe with [outputs.json](../../report/functional_blocks/outputs.json). It rewrites changed data, skips unchanged pictures, and regenerates the pilot sheets together when an input changes. Use `--redraw` to repeat rendering. Restore or reconcile any edited pictures first. The `--check` command reads the sources and compares all generated block records, pictures, index and published analysis. Edit only authored [pilot memberships](../../config/functional_blocks/pilots.yaml), [Wave A](../../config/functional_blocks/wave_a.yaml), [taxonomy](../../config/functional_blocks/taxonomy.yaml) and code. Preserve any local edits before a rebuild. Removed branches require a reviewed cleanup of obsolete generated records.

## Layout

| Location | Role |
|---|---|
| `survey/working.py` | One candidate and motif row per published project |
| `analysis/working.py` | Source validation, pin partitions, shared ports, comparison keys |
| `library/working.py` | OOMP parts and reverse lookup by board or function |
| `drawing/working.py` | Diagrams, sheet excerpts, placement and routing plots, pairs |
| `working.py` | Pilot and Wave A allow-lists, cache and validation |

Read the [Terra guide](AGENTS.md) and [design notes](NOTES.md) before changing assignments. No change to the existing board generators or the MCP server is required for this pilot.

## Interactive review

Open [the local explorer](../../report/functional_blocks/index.html) directly in a browser. All ten diagrams and the example data are embedded. Hover or focus a block to see its components. Block names and each segment of the full OOMP ID open the corresponding GitHub navigation folder. Choose **Compare** to inspect layouts inside the explorer. Component references and values open the matched electronic part on GitHub. Without a confirmed part they open the source BOM. Full component IDs use oom.lt, including explicitly labelled candidates.

[Category colours](../../config/functional_blocks/categories.yaml) describe a block’s role separately from its identity. The most specific configured path wins. For example the USB data filter is analog within the digital communication family. The PDF and SVG use the same hierarchy links as the browser. Keep references assigned to disjoint units when a part spans blocks.

The comparison page offers related examples, synchronized scale, a local close-up, schematic enlargement and pin assignments. The four extra source boards are excerpts only. Their verified local CAD and netlist hashes are checked on every build.

A single folder in `parts/` holds each design. Layouts are named inside it. The [source names](../../config/functional_blocks/design_numbers.yaml) take precedence in listed order. A product number is used if recorded. The Adafruit BME680 uses the repository name. The CH340C source uses its local short ID. The ADXL345 uses the linked holder's product reference. A name identifies the reference design, not a claim of earliest invention. Circuit keys keep terminal detail, including the reversed XBee resistor. Pinouts and LED branches remain nested in their parents.

Use [representatives.yaml](../../config/functional_blocks/representatives.yaml) to pin a real example with a short board ID and block number. The default is the first supported descendant. An ideal is a separate reviewed choice, initially null. Unsupported categories have no illustrated example. The regular navigation build also regenerates the illustrated hierarchy without counting these as PCB projects.

The board pages, per-design HTML and gallery are staged by `tools/package_pages.py`. GitHub Pages deployment follows the existing main-branch workflow. For browser review with Playwright and Microsoft Edge installed, run these commands after the main build.

```powershell
.\.venv\Scripts\python.exe -m boards.functional_blocks.web.review.working
.\.venv\Scripts\python.exe -m boards.functional_blocks.package.working
```

## Sensor harvest

The [Wave A report](../../report/functional_blocks/harvest/wave_a/README.md) links to the source packets, timings and peer reviews. Use the [search index](../../report/functional_blocks/block_search.json) offline or call the MCP tool `search_functional_blocks`. Each record resolves to an analysis file, project, module, layout, references and nets.

Run the browser review after the normal build, then the package command after verification. The review uses Edge and Playwright. Run `python -m pytest -q tests/test_functional_blocks.py tests/test_functional_blocks_web.py tests/test_pages_packaging.py` for the combined regression suite. Read the [agent guide](AGENTS.md) before expanding the allow-list.

## Board patterns

[Board patterns](../../parts/board_pattern/README.md) group boards by function. Follow [numbered examples](pattern_examples/README.md) to compare vendors. A pattern can have a reviewed definition and an observed frequency table. Keep these separate. See also [connector classification](connectors/README.md) and [bypass evidence](circuits/README.md).

Edit [board_patterns.yaml](../../config/functional_blocks/board_patterns.yaml). Run `python -m boards.functional_blocks.patterns.working` to publish patterns alone or use the full pilot command. Examples must resolve to a real board and match the recorded symbols, nets and source hashes. A board can be cited without assigning all its blocks.
