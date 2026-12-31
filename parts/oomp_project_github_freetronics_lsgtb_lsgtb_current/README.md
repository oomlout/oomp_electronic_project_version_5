# LSGTB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_lsgtb_lsgtb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_lsgtb_lsgtb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **3 of 15 eligible references (20.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | CUBESATBUSH | CUBESATBUS | No supported OOMP component family could be inferred. |
| H2 | CUBESATBUSH | CUBESATBUS | No supported OOMP component family could be inferred. |
| JP1 | M04SCREW | SCREWTERMINAL-3.5MM-4 | No supported OOMP component family could be inferred. |
| JP2 | M04SCREW | SCREWTERMINAL-3.5MM-4 | No supported OOMP component family could be inferred. |
| JP3 | M04SCREW | SCREWTERMINAL-3.5MM-4 | No supported OOMP component family could be inferred. |
| LED4 | BLUE 0402 | LED-0603 | LED package in the value conflicts with the land pattern. |
| LED5 | JADEGREEN 0402 | LED-0603 | LED package in the value conflicts with the land pattern. |
| MNT1 | HOLE3.2MM | HOLE32 | No supported OOMP component family could be inferred. |
| MNT2 | HOLE3.2MM | HOLE32 | No supported OOMP component family could be inferred. |
| MNT3 | HOLE3.2MM | HOLE32 | No supported OOMP component family could be inferred. |
| MNT4 | HOLE3.2MM | HOLE32 | No supported OOMP component family could be inferred. |
| X1 | DB25HP | M25HP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/LSGTB)


<!-- square:start -->
## Inside the board

[board_pattern_adapter_terminal](../board_pattern_adapter_terminal/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [CubeSat headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | H1, H2, MNT1, MNT2, MNT3, MNT4 |
| [Screw terminals](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_terminal](../functional_block_connector_terminal/README.md) | JP1, JP2, JP3, JP4 |
| [25-pin connection](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | X1 |
| [Rail indicators](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_led](../functional_block_indicator_led/README.md) | LED4, R11, LED5, R12 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at 6558d299c4](https://github.com/freetronics/LSGTB/tree/6558d299c41c9dc73eab84e791abd9d78e19fc14) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_lsgtb_lsgtb_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 3 placements, 0 missing models and 0 placements to review. 12 footprints remain unmatched.

Original design from [freetronics/LSGTB](https://github.com/freetronics/LSGTB). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_lsgtb_lsgtb_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_lsgtb_lsgtb_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_lsgtb_lsgtb_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_lsgtb_lsgtb_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A CubeSat bus adapter exposes power, two serial signals and spare lines at terminal blocks and a 25-pin connector.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 157 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check terminal order, battery rails and separate analogue ground before use.
<!-- catalogue-blocks:end -->
