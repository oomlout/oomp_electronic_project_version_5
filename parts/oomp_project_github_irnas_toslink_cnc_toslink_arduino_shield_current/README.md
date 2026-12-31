# toslink_arduino_shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_irnas_toslink_cnc_toslink_arduino_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_irnas_toslink_cnc_toslink_arduino_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 20 eligible references (20.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J2 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J3 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J4 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J5 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J6 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J7 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J8 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J9 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| P1 | Arduino UNO | arduino_footprint:ARDUINO_SHIELD | No supported OOMP component family could be inferred. |
| P2 | Toslink CNC Transciever | toslink_pcb:toslink_pcb | No supported OOMP component family could be inferred. |
| P3 | PoStep25-32_connector | postep_connector:VASCH5x2 | No supported OOMP component family could be inferred. |
| P4 | PoStep25-32_connector | postep_connector:VASCH5x2 | No supported OOMP component family could be inferred. |
| P5 | PoStep25-32_connector | postep_connector:VASCH5x2 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X04 | terminal_block_2_5mm_4pole:terminal_block_2_5mm_4pole | No supported OOMP component family could be inferred. |
| P7 | CONN_01X04 | terminal_block_2_5mm_4pole:terminal_block_2_5mm_4pole | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/IRNAS/ToslinkCNC)


<!-- square:start -->
## Inside the board

[board_pattern_controller_cnc](../board_pattern_controller_cnc/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Uno shield interface](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_board_to_board](../functional_block_connector_board_to_board/README.md) | P1 |
| [Optical interface connection](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_board_to_board](../functional_block_connector_board_to_board/README.md) | P2, J9 |
| [Three stepper interfaces](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | P3, P4, P5, R1 |
| [Trigger inputs](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_header_data](../functional_block_connector_header_data/README.md) | P6, R2, R3, R4 |
| [Limit inputs](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_header_data](../functional_block_connector_header_data/README.md) | P7 |
| [Interface selection](oomp_normalized/presentation/modules/B6.svg) | [functional_block_configuration_jumper](../functional_block_configuration_jumper/README.md) | J1, J2, J3, J4, J5, J6, J7, J8 |

[Arduino Uno headers](oomp_normalized/presentation/classifications/connector_standard_expansion_arduino_uno.svg) · [Arduino Uno](oomp_normalized/presentation/classifications/form_factor_arduino_uno.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 8185b34480](https://github.com/IRNAS/ToslinkCNC/tree/8185b34480adab512e7a136c66f6c2fb2e0067b5) · [Source manifest](../../config/part_details/oomp_project_github_irnas_toslink_cnc_toslink_arduino_shield_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 16 footprints remain unmatched.

Original design from [IRNAS/ToslinkCNC](https://github.com/IRNAS/ToslinkCNC). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_irnas_toslink_cnc_toslink_arduino_shield_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_irnas_toslink_cnc_toslink_arduino_shield_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

This shield distributes CNC step and direction signals between an Uno, a transceiver connector and three external stepper interfaces.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 122 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check bridge selections before connecting external drivers. Neither a transceiver nor a motor power stage is implemented by these connectors. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
