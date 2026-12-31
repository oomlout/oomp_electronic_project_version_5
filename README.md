# OOMP Electronic Projects

[Browse circuits on GitHub](docs/functional_blocks/README.md) · [Interactive squares](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/) · [Inside the CH552 power circuit](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5fe10d&block=B6)

Explore open hardware one board at a time. Follow a trace, find a component in the bill of materials, or download the original design alongside its KiCad conversion.

For local model training, see [KiCad fundamentals and starter workflows](dataset_generator/fundamentals/README.md) and [KiCad with OOMP](boards/kicad_with_oomp/README.md).

To [fill missing studio renders on a GPU computer](BUILDING.md#fill-missing-studio-renders-on-a-gpu-computer), preview with `action_render_run.bat --dry-run`, then run `action_render_run.bat`. Only the finished board PNGs go back into the checkout.

**[Browse all projects](navigation/oomp/project/github/README.md)** · **[Match coverage](report/matching_coverage.md)** · **[Board explorer on GitHub][explorer]** · **[Interactive BOM on GitHub][bom]** · **[Find boards by component][usage]**

Download the board explorer or interactive BOM from GitHub and open the HTML file in a browser. Both work offline.

[![Eight PCB assemblies rendered together in Blender, with a round Circuit Playground Express on the left, Bus Pirate 5 in the centre and Metro RP2350 on the right](docs/project-gallery.png)](docs/project-gallery.png)

*Eight boards at the same scale, rendered together in Blender. The colours are illustrative. Components appear where a matching 3D model could be placed.*

## From a board to its circuits

Follow the Adafruit BME680 from a family of sensor boards down to one voltage regulator. All three views work directly on GitHub.

| [Project](parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md#inside-the-board) | [Pattern](parts/board_pattern_sensor_environmental_multi_parameter/README.md) | [Function](parts/functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
|---|---|---|
| [<img src="report/functional_blocks/circuits/d42e21.png" width="290" alt="BME680 board modules">](parts/board_pattern_sensor_environmental_multi_parameter/example/example_0013/README.md) | [<img src="report/functional_blocks/circuits/d42e21_pattern.png" width="290" alt="Common modules on multi-parameter environmental boards">](parts/board_pattern_sensor_environmental_multi_parameter/README.md) | [<img src="report/functional_blocks/circuits/d42e21_function.png" width="290" alt="AP2112K input and output capacitors">](parts/functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
| Find the sensor, bus and regulator on one board. | Compare [102 environmental sensor boards](parts/board_pattern_sensor_environmental/example/README.md) across sources. | Trace C2 from VCC to ground and C3 from 3.3 V to ground. |

[Compare the BME680 and magnetic tile](report/functional_blocks/circuits/README.md) · [All board patterns](navigation/board_pattern/README.md) · [Functional blocks](navigation/functional_block/README.md) · [Connectors by use and pitch](navigation/functional_block/connector/README.md)

<!-- atlas-overview:start -->
## [Explore the board catalogue](navigation/README.md)

Browse 1,947 projects. The CAD and project records support at least one of these classifications for 1,673 boards. One board can appear in several groups.

| Browse by | Boards | Design question | Example |
|---|---:|---|---|
| [Interface](parts/interface/README.md) | 1,400 | Which signals carry the data? | [I²C](parts/interface_digital_i2c/example/example_0844/README.md) |
| [Connector standard](parts/connector_standard/README.md) | 674 | How are power and data arranged? | [Qwiic](parts/connector_standard_i2c_qwiic/example/example_0158/README.md) |
| [Form factor](parts/form_factor/README.md) | 174 | Which mechanical layout should I check? | [Uno header banks](parts/form_factor_arduino_uno/example/example_0020/README.md) |
| [Component role](parts/component_role/README.md) | 1,577 | What does this component do? | [Regulator input capacitor](parts/component_role_power_supply_input_bypass_capacitor/example/example_0474/README.md) |

[![Board outlines, named contacts and component roles](report/board_atlas/categories.png)](report/board_atlas/categories.png)

[Filter and compare boards](report/board_atlas/catalogue.md) · [Documentation coverage](report/board_atlas/README.md)

The [13 role sketches](report/board_atlas/component_roles.png) illustrate typical circuits. Board examples list the actual reference, pins and nets in Markdown. Check fit, voltage and pin order before reusing a design.
<!-- atlas-overview:end -->

## Inspect a design

The [local board inspector and MCP server](mcp_server/README.md) let you search by purpose, complexity, part, schematic symbol or signal. Open a [schematic](mcp_server/README.md#inspect-a-schematic), zoom in on an IC and follow its pins to the copper layers. Check [schematic coverage](report/mcp_schematics.md) and [PCB coverage](report/mcp_assets.md).

For local training, [build the KiCad dataset](dataset_generator/README.md) from saved schematics and board geometry with [action_generate_dataset.bat](action_generate_dataset.bat).

## Pick a board

| Project | What to look for |
| --- | --- |
| [Bus Pirate 5][pirate] | Select a net in the [board explorer][explorer] to see its route. Find the connected parts in the [interactive BOM][bom]. |
| [Circuit Playground Express][circuit] | Follow the ring of edge pads around the circular PCB in the [placement drawing][ring]. |
| [Feather RP2040][feather] | Compare the [schematic][schematic] with the [OOMP KiCad design][cad] and see which parts have 3D models in the [placement report][coverage]. |
| [ADXL345 STEMMA QT][motion] | Inspect the [component matches][matches] and the [printable OOBB holder][holder] that uses its four mounting holes. |

Also in the render · [Metro RP2350][metro] · [CharliePlex LED grid][grid] · [PCA9685 servo driver][pwm] · [QT Py RP2040][qt]

**Browse by source** · [Adafruit](navigation/oomp/project/github/adafruit/README.md) · [SparkFun](navigation/oomp/project/github/sparkfun/README.md) · [SparkFun X](navigation/oomp/project/github/sparkfun_x/README.md) · [Soldered Electronics](navigation/oomp/project/github/soldered_electronics/README.md) · [Dangerous Prototypes](navigation/oomp/project/github/dangerousprototypes/README.md) · [Electrolama](navigation/oomp/project/github/electrolama/README.md) · [Hanqaqa](navigation/oomp/project/github/hanqaqa/README.md) · [Jedp](navigation/oomp/project/github/jedp/README.md)

## Collection progress

<!-- project-status:start -->
**26 December 2026** · 1,883 board records, including revisions. 1,883 have a source PCB (1,677 Eagle and 206 KiCad). 0 still need source files.

| Available in this checkout | Boards |
| --- | ---: |
| Converted or native KiCad PCB | 1,883 |
| Component match and exception reports | 1,883 |
| Board README | 1,883 |
| Printable board reference | 1,883 |
| Dimensioned outline and connector guide | 1,879 |
| Board explorer and interactive BOM | 523 |
| OOMP KiCad PCB | 523 |
| Gerber archive, assembly BOM and placement file | 523 |
| Blender studio render | 907 |

Across the saved reports, OOMP matched **34,433 of 48,458 eligible references (71.1%)**. **14,025** remain unmatched. Each occurrence counts separately, even when several boards use the same part.
<!-- project-status:end -->

A board can appear in several rows. Conversion and matching run ahead of the drawings, interactive pages and renders. Each board README shows the available outputs and explains which references still need a match.

## Inside a project

Each [board definition](config/part_details/README.md) keeps its original design, source details and CAD measurements together. Open the ADXL345 [one-page reference][reference], [dimensioned drawing][dimensions] or [pin guide][pinout]. Connector descriptions are AI-assisted and need checking against the schematic.

Open a folder under [`parts/`](parts/) to find its README and `oomp_normalized/` directory. The links below use the ADXL345 as a worked example.

| Folder | Contents |
| --- | --- |
| [`original/`][original] | Upstream Eagle or KiCad sources, renamed to `working.*`, with the source repository, revision and file hashes in the manifest. |
| [`original_converted/`][converted] | A KiCad copy of the design before OOMP matching. |
| [`oomp/`][oomp] | Matching evidence, the OOMP KiCad design, local libraries, validation and [fabrication files][production]. |
| [`presentation/`][media] | Placement drawings, render, schematic, web viewers, part counts and [unmatched references][exceptions]. |
| [`mcp_assets/`][inspection] | [Schematic sheets][circuit], logical netlist, measured routes and aligned [front][front-cu] and [back copper][back-cu]. |

**Before ordering boards**, review the [design-rule report][drc], part substitutions and [missing LCSC codes][lcsc]. A generated fabrication package can still contain unresolved issues.

## Build or contribute

- [Set up a checkout](BUILDING.md#set-up-a-local-checkout) and run `python action_doctor.py` to check your tools.
- Run `make.bat <id>` for [one local build](BUILDING.md#local-board-builds). See the [AI guide](README_AI.md) and [asset report](report/board_assets.md).
- [Build a selected board](BUILDING.md#build-a-selected-project) or [match components without rendering](BUILDING.md#extract-and-match-without-rendering). The Windows launchers default to the full queue. Several actions commit and push after 100 distinct completed boards.
- [Add a project](ADDING_PROJECTS.md), [edit board definitions](config/README.md) or [link a verified holder](config/README.md#board-holders).
- [Refresh these counts and the Blender gallery](BUILDING.md#refresh-the-repository-overview) after generating new outputs.

[Board explorer guide](kicad_agents/BOARD_EXPLORER_GUIDE.md) · [OOMP component catalogue](https://github.com/oomlout/oomp_electronic_version_5) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5) · [Production guide](kicad_agents/PRODUCTION_JLC_GUIDE.md)

[pirate]: parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/README.md
[circuit]: parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md
[feather]: parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/README.md
[motion]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md
[reference]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/board_reference.pdf
[dimensions]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/dimensions_a4.pdf
[pinout]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/images/pinout.pdf
[metro]: parts/oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md
[grid]: parts/oomp_project_github_adafruit_adafruit_is31_fl3731_charlie_plex_led_breakout_pcb_adafruit_is31_fl3731_charlie_plex_grid_current/README.md
[pwm]: parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/README.md
[qt]: parts/oomp_project_github_adafruit_adafruit_qt_py_rp2040_pcb_adafruit_qt_py_rp2040_current/README.md
[explorer]: https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/oomp_normalized/presentation/board_explorer.html
[bom]: https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/oomp_normalized/presentation/ibom.html
[usage]: https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html
[holder]: https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_sensor_motion_accelerometer_adxl345_stemma_qt_adafruit_1231/
[ring]: parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/presentation/data/generated_data/src/board.png
[schematic]: parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/oomp_normalized/presentation/data/generated_data/src/schematic.svg
[cad]: parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/oomp_normalized/oomp/
[coverage]: parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/oomp_normalized/presentation/coverage.json
[matches]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/matches.json
[original]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/original/
[converted]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/original_converted/
[oomp]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/
[production]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/production/
[media]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/
[inspection]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/
[circuit]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/schematic/sheets.pdf
[front-cu]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/layers/F.Cu.png
[back-cu]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/mcp_assets/layers/B.Cu.png
[exceptions]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/unmatched_parts.json
[drc]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/production/data/drc.json
[lcsc]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/production/bom_missing_lcsc.csv

## Circuit catalogue

[Browse the functional block library](parts/functional_block/README.md) by technical function. Each family lists its more specific variants and numbered examples. Open an example to find its boards, layouts and evidence.

[Browse board patterns](navigation/board_pattern/CATALOGUE.md) · [Compare circuit blocks](navigation/functional_block/CATALOGUE.md) · [Check review status](report/functional_blocks/harvest/catalogue/dashboard.md)

Choose a function to find boards that use it. Each board’s **Inside the board** section links its circuits, component IDs and original design taxonomy. The catalogue includes provisional examples. Review status covers CAD evidence only.

| [Power supplies](docs/functional_blocks/power_supply/README.md) | [Microcontrollers](docs/functional_blocks/controller/README.md) | [Connectors](docs/functional_blocks/connector/README.md) |
|---|---|---|
| [Sensors](docs/functional_blocks/sensor/README.md) | [Indicators](docs/functional_blocks/indicator/README.md) | [All functions](docs/functional_blocks/README.md) |

[![CH552 modules, regulator and components](report/functional_blocks/proposals/patterns/inside.png)](parts/oomp_project_github_adafruit_adafruit_ch552_qt_py_pcb_adafruit_ch552_qt_py_current/README.md#inside-the-board)

[Find headers by function](navigation/functional_block/connector/header/BY_FUNCTION.md) to see what each header exposes and which pins it connects.

[Catalogue results](report/functional_blocks/harvest/catalogue/reviews/M.md) · [Open board questions](report/functional_blocks/harvest/catalogue/reconciliation/decisions.md) · [Compare manufacturers](report/functional_blocks/harvest/catalogue/reconciliation/vendor_comparisons.csv)
