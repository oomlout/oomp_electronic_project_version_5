# WLED_Controller

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_f2daz_wled_pcb_d1_mini_wled_controller_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_f2daz_wled_pcb_d1_mini_wled_controller_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

## Component matching

OOMP matched **1 of 7 eligible references (14.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| REF** | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C 1000µF | Capacitor_THT:CP_Radial_D10.0mm_P5.00mm | Component family was inferred, but package size was not. |
| J1 | Screw_Terminal_01x04 | TerminalBlock:TerminalBlock_bornier-4_P5.08mm | No supported OOMP component family could be inferred. |
| J2 | Screw_Terminal_01x02 | TerminalBlock:TerminalBlock_bornier-2_P5.08mm | No supported OOMP component family could be inferred. |
| R1 | R 330Ω | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| U1 | WeMos_D1_mini | Module:WEMOS_D1_mini_light | No supported OOMP component family could be inferred. |
| U2 | SN74AHCT125N | Package_DIP:DIP-14_W7.62mm_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/f2daz/WLED_PCB_D1_Mini)


<!-- square:start -->
## Inside the board

[board_pattern_lighting_controller](../board_pattern_lighting_controller/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Resistor](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R1 |
| [Terminal](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_terminal](../functional_block_connector_terminal/README.md) | J2 |
| [Terminal](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_terminal](../functional_block_connector_terminal/README.md) | J1 |
| [Bypass](oomp_normalized/presentation/modules/B4.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) | C1 |
| [Device](oomp_normalized/presentation/modules/B5.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U2 |
| [Device](oomp_normalized/presentation/modules/B6.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U1 |

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 5fc3f6d5cb](https://github.com/f2daz/WLED_PCB_D1_Mini/tree/5fc3f6d5cbd09911925cd97d880d40ea84721bcb) · [Source manifest](../../config/part_details/oomp_project_github_f2daz_wled_pcb_d1_mini_wled_controller_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [f2daz/WLED_PCB_D1_Mini](https://github.com/f2daz/WLED_PCB_D1_Mini). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_f2daz_wled_pcb_d1_mini_wled_controller_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_f2daz_wled_pcb_d1_mini_wled_controller_current/original/upstream/2-README.md)

KiCad symbol cache recovered from [commit 04498e3bda](https://raw.githubusercontent.com/f2daz/WLED_PCB_D1_Mini/04498e3bdac727690c63af1c79e500f3ecf88336/WLED_Controller-cache.lib). PCB, schematic and project files match byte for byte.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including SN74AHCT125N. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
