# FeederShieldMega

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 27 eligible references (59.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2, J4, J5, J6, J7, J8, J9, J10 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1000uF 16V | CPOL-RADIAL-5.08-10X18-FLAT | Component family was inferred, but package size was not. |
| J11 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| J12 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| J13 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| J14 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| J15 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| J16 | M02X5-SHROUDED | 2X05-2.54-SHROUDED | No supported OOMP component family could be inferred. |
| MOD1 | OLED-I2C128X32-0.91-HEADER | OLED-128X32-0.91-HEADER | Component family was inferred, but package size was not. |
| MOD2 | DC5V3A-SMT | DC5V3A-SMT | No supported OOMP component family could be inferred. |
| Q1 | NTD5867NLT4G | DPACK | Component family was inferred, but package size was not. |
| S1 | TAC_SWITCH-PTH-6 | TACTILE-PTH-6MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/FeederShieldMega)


<!-- square:start -->
## Inside the board

[board_pattern_controller](../board_pattern_controller/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Mega controller headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | J1, J2, J3, J4, J5, J6, J7, J8, J9, J10, S1 |
| [Six feeder headers](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | J11, J12, J13, J14, J15, J16 |
| [Feeder return switch](oomp_normalized/presentation/modules/B3.svg) | [functional_block_drive_mosfet](../functional_block_drive_mosfet/README.md) | Q1, R1, R2, LED1, R3 |
| [5 V module](oomp_normalized/presentation/modules/B4.svg) | [functional_block_power_supply_converter](../functional_block_power_supply_converter/README.md) | MOD2, C1, JP1, JP2 |
| [OLED module](oomp_normalized/presentation/modules/B5.svg) | [functional_block_display_oled](../functional_block_display_oled/README.md) | MOD1 |

[Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at ed5436f66d](https://github.com/freetronics/FeederShieldMega/tree/ed5436f66d04dab8095b04c1ebc1aeccd364c7b7) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 16 placements, 0 missing models and 0 placements to review. 11 footprints remain unmatched.

Original design from [freetronics/FeederShieldMega](https://github.com/freetronics/FeederShieldMega). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_feeder_shield_mega_feeder_shield_mega_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An Arduino Mega shield groups feeder controls into six headers with a common switched return and an OLED interface.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 175 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify pin order and the separate 5V_2 contact. Do not assume it is tied to F_5V.
<!-- catalogue-blocks:end -->
