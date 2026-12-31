# ESP1SH

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 37 eligible references (73.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J4, J5, J6, J7, SL1, SL4, SL9, SL10 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, SL2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, SL3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R6 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SL5, SL6, SL7, SL8 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF 6.3V A TANT | EIA3216 | Polarized EIA-3216 requires a compatible polarized capacitor with a verified voltage rating. |
| J8 | ICSP | 2X03PTH | No supported OOMP component family could be inferred. |
| J9 | ESP01 | ESP01 | No supported OOMP component family could be inferred. |
| Q1 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |
| Q2 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |
| REG1 | LD1117-SOT89 | SOT89 | PCB pad count or mounting type conflicts with the inferred part. |
| REG2 | LD1117-SOT223 | SOT223 | PCB pad count or mounting type conflicts with the inferred part. |
| SJ1 | ENABLE | SJC | No supported OOMP component family could be inferred. |
| SW1 | RESET | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |
| SW2 | REFLASH | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/ESP1SH)


<!-- square:start -->
## Inside the board

[board_pattern_radio_wifi](../board_pattern_radio_wifi/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Shield headers](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | J1, J2, J3, J4, J6, J8, SL1, SL2, SL3, SL4, SL9, SL10 |
| [3.3 V supply](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_supply_linear_regulator](../functional_block_power_supply_linear_regulator/README.md) | REG1, REG2, C1, C2, LED1, R5 |
| [UART translation](oomp_normalized/presentation/modules/B3.svg) | [functional_block_level_translation_mosfet](../functional_block_level_translation_mosfet/README.md) | Q1, Q2, R1, R2, R3, R4, J5, J7 |
| [ESP01 socket](oomp_normalized/presentation/modules/B4.svg) | [functional_block_radio_wifi](../functional_block_radio_wifi/README.md) | J9, SL5, SL6, SL7, SL8 |
| [Boot and reset](oomp_normalized/presentation/modules/B5.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) | SW1, SW2, R6, SJ1, JP1, D1 |

[Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 0e7f9ff985](https://github.com/freetronics/ESP1SH/tree/0e7f9ff985ce3542e0ca24279724838fda367796) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 27 placements, 0 missing models and 0 placements to review. 10 footprints remain unmatched.

Original design from [freetronics/ESP1SH](https://github.com/freetronics/ESP1SH). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_esp1_sh_esp1_sh_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The shield adapts a Wi-Fi module to configurable serial and boot connections with a local 3.3 V rail.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 164 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm serial patching, reset links and regulator population. The module serial lines do not directly join D0 and D1.
<!-- catalogue-blocks:end -->
