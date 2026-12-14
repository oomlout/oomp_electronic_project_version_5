# OOMP Electronic Projects

Explore open hardware one board at a time. Follow a trace, find a component in the bill of materials, or download the original design alongside its KiCad conversion.

**[Browse all projects](navigation/oomp/project/github/README.md)** · **[Open a board explorer][explorer]** · **[Try an interactive BOM][bom]** · **[Find boards by component][usage]**

[![Eight PCB assemblies rendered together in Blender, with a round Circuit Playground Express on the left, Bus Pirate 5 in the centre and Metro RP2350 on the right](docs/project-gallery.png)](docs/project-gallery.png)

*Eight boards at the same scale, rendered together in Blender. The colours are illustrative. Components appear where a matching 3D model could be placed.*

## Pick a board

| Project | What to look for |
| --- | --- |
| [Bus Pirate 5][pirate] | Select a net in the [board explorer][explorer] to see its route, then locate the parts it connects in the [interactive BOM][bom]. |
| [Circuit Playground Express][circuit] | Follow the ring of edge pads around the circular PCB in the [placement drawing][ring]. |
| [Feather RP2040][feather] | Compare the [schematic][schematic] with the [OOMP KiCad design][cad] and see which parts have 3D models in the [placement report][coverage]. |
| [ADXL345 STEMMA QT][motion] | Inspect the [component matches][matches] and the [printable OOBB holder][holder] that uses its four mounting holes. |

Also in the render · [Metro RP2350][metro] · [CharliePlex LED grid][grid] · [PCA9685 servo driver][pwm] · [QT Py RP2040][qt]

**Browse by source** · [Adafruit](navigation/oomp/project/github/adafruit/README.md) · [SparkFun](navigation/oomp/project/github/sparkfun/README.md) · [SparkFun X](navigation/oomp/project/github/sparkfun_x/README.md) · [Soldered Electronics](navigation/oomp/project/github/soldered_electronics/README.md) · [Dangerous Prototypes](navigation/oomp/project/github/dangerousprototypes/README.md) · [Electrolama](navigation/oomp/project/github/electrolama/README.md) · [Hanqaqa](navigation/oomp/project/github/hanqaqa/README.md) · [Jedp](navigation/oomp/project/github/jedp/README.md)

## Collection progress

<!-- project-status:start -->
**14 December 2026** · 967 board records, including revisions. 906 have a source PCB (756 Eagle and 150 KiCad). 61 still need source files.

| Available in this checkout | Boards |
| --- | ---: |
| Converted or native KiCad PCB | 905 |
| Component match and exception reports | 904 |
| Board README | 525 |
| Board explorer and interactive BOM | 521 |
| OOMP KiCad PCB | 521 |
| Gerber archive, assembly BOM and placement file | 521 |
| Blender studio render | 516 |

Across the saved reports, OOMP matched **18,028 of 24,965 eligible references (72.2%)**. **6,937** remain unmatched. Each occurrence counts separately, even when several boards use the same part.
<!-- project-status:end -->

A board can appear in several rows. Conversion and matching run ahead of the drawings, interactive pages and renders. Each board README shows the available outputs and explains which references still need a match.

## Inside a project

Open a folder under [`parts/`](parts/) to find its README and `oomp_normalized/` directory. The links below use the ADXL345 as a worked example.

| Folder | Contents |
| --- | --- |
| [`original/`][original] | Upstream Eagle or KiCad sources, renamed to `working.*`, with the source repository, revision and file hashes in the manifest. |
| [`original_converted/`][converted] | A KiCad copy of the design before OOMP matching. |
| [`oomp/`][oomp] | Matching evidence, the OOMP KiCad design, local libraries, validation and [fabrication files][production]. |
| [`presentation/`][media] | Placement drawings, render, schematic, web viewers, part counts and [unmatched references][exceptions]. |

**Before ordering boards**, review the [design-rule report][drc], part substitutions and [missing LCSC codes][lcsc]. A generated fabrication package can still contain unresolved issues.

## Build or contribute

- [Set up a checkout](BUILDING.md#set-up-a-local-checkout) and run `python action_doctor.py` to check your tools.
- [Build a selected board](BUILDING.md#build-a-selected-project) or [match components without rendering](BUILDING.md#extract-and-match-without-rendering). The Windows launchers default to the full queue. Several actions commit and push after 100 distinct completed boards.
- [Add a project](ADDING_PROJECTS.md), [edit board definitions](config/README.md) or [link a verified holder](config/README.md#board-holders).
- [Refresh these counts and the Blender gallery](BUILDING.md#refresh-the-repository-overview) after generating new outputs.

[Board explorer guide](kicad_agents/BOARD_EXPLORER_GUIDE.md) · [OOMP component catalogue](https://github.com/oomlout/oomp_electronic_version_5) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5) · [Production guide](kicad_agents/PRODUCTION_JLC_GUIDE.md)

[pirate]: parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/README.md
[circuit]: parts/oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md
[feather]: parts/oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_current/README.md
[motion]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md
[metro]: parts/oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/README.md
[grid]: parts/oomp_project_github_adafruit_adafruit_is31_fl3731_charlie_plex_led_breakout_pcb_adafruit_is31_fl3731_charlie_plex_grid_current/README.md
[pwm]: parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/README.md
[qt]: parts/oomp_project_github_adafruit_adafruit_qt_py_rp2040_pcb_adafruit_qt_py_rp2040_current/README.md
[explorer]: https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/board_explorer.html
[bom]: https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/data/interactivehtmlbom/ibom.html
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
[exceptions]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/unmatched_parts.json
[drc]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/production/data/drc.json
[lcsc]: parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/oomp/production/bom_missing_lcsc.csv
