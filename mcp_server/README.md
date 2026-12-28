# OOMP board inspector

Find a reference circuit, read its schematic and follow a signal from a symbol pin to the routed board. The inspector reads local KiCad files and writes derived assets without changing CAD or publishing to Git.

[Agent guide](AI.md) · [Asset audit](../report/mcp_assets.md) · [Example routing report](../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/routing.json)

| ADXL345 front copper | Back copper, same orientation |
| --- | --- |
| [![ADXL345 front copper][front]][front] | [![ADXL345 back copper][back]][back] |

[front]: ../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/layers/F.Cu.png
[back]: ../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/layers/B.Cu.png

## Start locally

Run from the repository root on Windows. The setup script creates an isolated Python 3.12 environment and builds the search index. Cached images can be read without KiCad. New plots require a compatible `kicad-cli` on PATH, in the KiCad installation or specified by `KICAD_CLI`.

```bat
action_setup_server_mcp.bat
action_start_server_mcp.bat
```

The default launcher binds all IPv4 interfaces on port 8900. Open the [board inspector](http://oompprojectmcp.bv:8900/) and click a net to highlight it. Use **Streamable HTTP** at `http://oompprojectmcp.bv:8900/mcp` on the trusted LAN. Localhost and 127.0.0.1 still work. HTTP has no login. Only the configured hostnames and same-origin browser requests are accepted.

Stop with Ctrl+C or `action_stop_server_mcp.bat`. For loopback only use `action_start_server_mcp.bat serve --host 127.0.0.1`. For another LAN port use `serve --host 0.0.0.0 --port 8901` on the start script and `--port 8901` on the stop script.

The server console shows one summary per request. For example, a search that returns two of five matches might show

```text
127.0.0.1 POST /mcp tools/call search_boards query=ADXL345 limit=2 | 2/5 items | 200 | 14 ms
```

Look for `tool error` even when HTTP returns `200`. Summaries include selected arguments such as search text and board IDs, shorten long values and omit response bodies. Stdio clients receive the summaries on stderr.

For **stdio**, let your client start the process directly. Adjust the paths for other checkouts. No separate HTTP process is required.

```json
{
  "mcpServers": {
    "oomp-projects": {
      "command": "C:/gh/oomp_electronic_project_version_5/mcp_server/.venv/Scripts/python.exe",
      "args": ["-m", "mcp_server", "stdio"],
      "cwd": "C:/gh/oomp_electronic_project_version_5"
    }
  }
}
```

## Try a design question

> Find two current sensor breakouts with an SCL net. Compare their via counts and track widths, show both copper layers and explain what the saved files can tell us about the return path.

| Task | Tools |
| --- | --- |
| Find patterns across vendors or boards containing several functions | `search_board_patterns` |
| Locate a numbered example, design, net or header role | `search_functional_blocks` |
| Inspect a board's pattern evidence, nested modules and individual pins | `get_board_blocks`, `get_board_image` with layer `functional_blocks` |
| Identify circuit and layout differences between two blocks | `compare_functional_blocks` |
| Inspect logical circuits, sheets, labels and notes | `get_schematic`, `get_schematic_sheet` |
| Follow pin assignments and nearby parts | `get_schematic_symbols`, `get_schematic_net`, `get_schematic_circuit` |
| Inspect a page or component and compare it with the physical board | `get_schematic_image`, `compare_schematic_pcb` |
| Find boards by purpose, revision, component, net, layer count or complexity | `catalog_summary`, `search_boards`, `compare_boards` |
| Read project settings, files, dimensions and classification evidence | `get_board`, `get_kicad_project` |
| Inspect matched parts, candidate IDs and pad connections | `get_components`, `get_pinout`, `get_connections` |
| Measure saved tracks and inspect geometry | `get_routing`, `get_net_route`, `measure_route` |
| Prepare images and get native PNG content | `generate_mcp_assets`, `get_board_image` |
| Reload definitions and saved routing summaries | `refresh_catalog` |

Try asking the agent to compare block B3 on SparkFun BMP384 boards `0c4fe4` and `fc6419`. They share a numbered example and circuit signature, but the component placements differ. The [agent walkthrough](AI.md#find-and-compare-circuits) also covers the BME680 across vendors. These tools read the saved harvest and require no CAD regeneration.

Call `search_boards` with the following arguments to generate or reuse both copper images for each result. Up to three results can be prepared in one search. Use their returned resource URIs or call `get_board_image` to retrieve pixels.

```json
{"board_type":"sensor_breakout","net":"SCL","current_only":true,"limit":2,"generate_layers":["F.Cu","B.Cu"]}
```

For a specific example, call `get_board_image` with `{"identifier":"6afc22","layer":"F.Cu","net":"INT1"}`. Try the [highlighted route](http://127.0.0.1:8900/image/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/F.Cu?net=INT1). The [agent guide](AI.md) explains how to measure this path. An unresolved path can reflect missing endpoint data or zone connectivity. Net totals include branches and exclude vertical distance through vias.

The server also provides the `review_board` prompt and resources `oomp-project://docs/agent`, `oomp-project://board/{identifier}` and `oomp-project://image/{identifier}/{layer}`. Use full project IDs in resource paths. See [tool schemas](http://127.0.0.1:8900/api/tools) or run `action_start_server_mcp.bat list`. The local JSON API takes a POST of the argument object at `/api/tools/<name>`.

## Inspect a schematic

Open the [inspector](http://127.0.0.1:8900/) and select **Schematic**. Pick a sheet, click a reference to zoom in and select a pin's net. The terminal list shows the components involved. When routed copper exists, **Show on PCB** opens the highlighted route.

Try the [ADXL345 schematic PDF](../parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/schematic/sheets.pdf) and [U1 close-up on the local server](http://127.0.0.1:8900/schematic/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/1?reference=U1). The title says ADXL345 while the exported symbol value is ADXL343. For this revision, INT1 connects U1 pin 8 to JP1 pin 6.

Search for designs with a particular chip and signal using `search_boards`.

```json
{"has_schematic":true,"schematic_symbol":"ADXL343","schematic_net":"INT1","limit":2,"generate_schematic":true}
```

You can also filter by `schematic_pin`, `min_sheets`, `min_symbols` and `max_symbols`, or sort by `sheets`, `schematic_symbols` and `schematic_nets`. Filters apply independently across a board. Use the actual pin list to check a connection. Detailed filters use indexed exports. With a fresh checkout, search by title or type and request `generate_schematic` to prepare up to three results. Run `refresh_catalog` after adding exports.

Each available design gets a vector `sheets.pdf`, a searchable `netlist.json` and a checksum `manifest.json` under `oomp_normalized/mcp_assets/schematic/`. KiCad CLI generates them together from a temporary project. On demand, the server renders pages and close-ups from the PDF. This keeps tiny text readable and avoids storing many overlapping PNGs. No KiCad installation is needed to use a complete cache.

```bat
action_generate_mcp_schematics.bat all --jobs 3
action_generate_mcp_schematics.bat oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current
mcp_server\.venv\Scripts\python.exe -m mcp_server.schematic.verification.working
```

Add `--with-schematics` to the regular asset generator for a combined run. Changes to any saved schematic sheet or project file invalidate its cache. Use `--force` after upgrading KiCad. The [schematic audit](../report/mcp_schematics.md) identifies missing designs and source limitations. Standalone child sheets lack the parent's connections. Comparing netlists checks pin assignments only. It cannot validate electrical rules or physical continuity.

## Prepare and check assets

```bat
action_generate_mcp_assets.bat all --routing-only
action_generate_mcp_assets.bat all --layers "F.Cu,B.Cu,F.Silkscreen,B.Silkscreen,Edge.Cuts" --jobs 4
action_generate_mcp_assets.bat oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current --layers all
mcp_server\.venv\Scripts\python.exe -m mcp_server.verification.working
```

The last command checks the five common layers and all additional cached images. Use `--routing-only` to audit a routing-only build. The generator defaults to all supported layers, including inner copper, mask, paste, courtyard and fabrication. Use `--layers copper` for just the enabled copper stack. A layer may be blank, particularly after an Eagle conversion.

Each board stores `routing.json`, `features.json.gz`, `routing_manifest.json`, `layers.json` and `layers/*.png` under `parts/<id>/oomp_normalized/mcp_assets/`. Unchanged files are reused. `--force` recomputes requested outputs, for example after a KiCad upgrade. Locally edited output files are protected. Net highlights are applied in memory. Existing presentation images are served from their original locations.

After changing CAD, rerun the normal conversion and board metadata steps, then refresh the relevant MCP assets. The generator updates the local index in `build/mcp/`. Call `refresh_catalog` in any already running client session or restart the server.

## Classification

Tags can overlap. A small sensor carrier can be both a simple breakout and a sensor breakout. The [classifier](classification/working.py) infers types from names, holder metadata and chip markings. To replace inferred tags, add `mcp.types` and supporting `mcp.evidence` to the board's definition in `config/part_details/<id>/working.yaml`.

Complexity is a relative score. Add a point for each threshold exceeded by component count (12, 35, 90), track count (100, 400, 1,200), via count (10, 50, 160) and copper layer count (2, 4, 6). Simple starts at 0, moderate at 3, complex at 6 and advanced at 9. Definitions awaiting routing data get a provisional estimate based on component count alone.
