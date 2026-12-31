# TESTFREENFET

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 24 eligible references (70.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, POWER0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_560_ohm`](https://oom.lt/electronic_resistor_0603_560_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | WS2811-SOP8 | SO08-SKINNYPADS | No supported OOMP component family could be inferred. |
| JP3 | DRAIN | 1X01_2_1_MM | Oversized single terminal. A one-pin header and a wire connection are not interchangeable. |
| JP4 | SOURCE | 1X01_2_1_MM | Oversized single terminal. A one-pin header and a wire connection are not interchangeable. |
| PIEZO0 | BUZZERSMD12X12 | BUZZER-12X12-SMT | No supported OOMP component family could be inferred. |
| PIEZO2 | PIEZOPOLARISED | PIEZO12MMWIDEPOLARISED | No supported OOMP component family could be inferred. |
| S1 | RESET | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | START | TACTILE-PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/TESTFREENFET)


<!-- square:start -->
## Inside the board

[board_pattern_test_fixture](../board_pattern_test_fixture/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | LED4, R5 |
| [Indicator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | LED1, R1 |
| [Indicator](oomp_normalized/presentation/modules/B3.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | LED3, R3 |
| [Indicator](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | LED2, R2 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R4 |
| [Resistor](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R6 |
| [Header](oomp_normalized/presentation/modules/B8.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B9.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP3 |
| [Header](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J3 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP5 |
| [Header](oomp_normalized/presentation/modules/B13.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP6 |
| [Header](oomp_normalized/presentation/modules/B14.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | POWER0 |
| [Header](oomp_normalized/presentation/modules/B15.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP4 |
| [Status](oomp_normalized/presentation/modules/B16.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | IC1 |
| [Switch](oomp_normalized/presentation/modules/B17.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | S2 |
| [Reset](oomp_normalized/presentation/modules/B18.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) | S1 |
| [Device](oomp_normalized/presentation/modules/B19.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | PIEZO0 |
| [Device](oomp_normalized/presentation/modules/B20.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | PIEZO2 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 407d4febc0](https://github.com/freetronics/TESTFREENFET/tree/407d4febc05538df8e50166409291fda51de3789) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 17 placements, 0 missing models and 0 placements to review. 7 footprints remain unmatched.

Original design from [freetronics/TESTFREENFET](https://github.com/freetronics/TESTFREENFET). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-Changes.txt](../../config/part_details/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/original/upstream/1-Changes.txt) · [2-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/original/upstream/2-Contrib.txt) · [3-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/original/upstream/3-License_TAPR.txt)

Hardware notice · [TAPR-OHL-1.0](../../config/part_details/oomp_project_github_freetronics_testfreenfet_testfreenfet_current/original/upstream/3-License_TAPR.txt#L1) · Project hardware licence file. Local review only. Confirm attribution, version, changes and notification terms before distribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including GREEN PASS. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
