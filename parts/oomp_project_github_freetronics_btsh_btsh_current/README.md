# BTSH

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_btsh_btsh_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_btsh_btsh_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 31 eligible references (80.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J4, J5, J6, J7, SL1, SL4, SL8, SL9 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, SL2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, SL3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SL5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SL6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | HC-05 | BLUETOOTH_SMD | No supported OOMP component family could be inferred. |
| J8 | ICSP | 2X03PTH | No supported OOMP component family could be inferred. |
| Q1 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |
| Q2 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SL7 | ICSP-BT | 2X03PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/BTSH)


<!-- square:start -->
## Inside the board

[board_pattern_radio_bluetooth](../board_pattern_radio_bluetooth/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Stacking headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | J1, J2, J3, J4, SL1, SL2, SL3, SL4, SL8, SL9, J8, S1, J6 |
| [HC-05 module](oomp_normalized/presentation/modules/B2.svg) | [functional_block_radio_bluetooth](../functional_block_radio_bluetooth/README.md) | IC1, SL5, SL6, SL7 |
| [Serial level translation](oomp_normalized/presentation/modules/B3.svg) | [functional_block_interface_level_translation](../functional_block_interface_level_translation/README.md) | Q1, Q2, R1, R2, R3, R4, J5, J7 |
| [Module and power indicators](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_led](../functional_block_indicator_led/README.md) | LED1, LED2, LED3, R5, R6, R7 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 61ba3d01d3](https://github.com/freetronics/BTSH/tree/61ba3d01d334c91e0ba735298c399ba46eb84169) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_btsh_btsh_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 25 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [freetronics/BTSH](https://github.com/freetronics/BTSH). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_btsh_btsh_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_btsh_btsh_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_btsh_btsh_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_btsh_btsh_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An Arduino-format board connects an HC-05 to level-shifted serial contacts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 183 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

TX and RX end at separate pads. Verify any external links to the host serial pins.
<!-- catalogue-blocks:end -->
