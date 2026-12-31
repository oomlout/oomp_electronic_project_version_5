# HBridge

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_hbridge_hbridge_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_hbridge_hbridge_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 38 eligible references (57.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, SL1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2, H3, SL2, SL3 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H4, SL4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R11 | 3 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R7 | 2 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| SL5, SL6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 100uF 50V | PANASONIC_E | Component family was inferred, but package size was not. |
| H5 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| H6 | Power | W237-132 | No supported OOMP component family could be inferred. |
| H7 | Output A | W237-132 | No supported OOMP component family could be inferred. |
| H8 | Output B | W237-132 | No supported OOMP component family could be inferred. |
| IC1 | 74HC08D SOIC-14 | SO14 | No supported OOMP component family could be inferred. |
| IC2 | A4954 TSSOP-16 | TSSOP16-LP | No supported OOMP component family could be inferred. |
| JP1 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| JP2 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| R5 | 953R 1% 0603 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 953R 1% 0603 | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 0.25R 1W 2010 | R2010 | Component family was inferred, but package size was not. |
| R10 | 0.25R 1W 2010 | R2010 | Component family was inferred, but package size was not. |
| S1 | SWITCH-DP3T MS-23C01 | MS-23C01 | No supported OOMP component family could be inferred. |
| S2 | SWITCH-DP3T MS-23C01 | MS-23C01 | No supported OOMP component family could be inferred. |
| S3 | RESET | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/HBridge)


<!-- square:start -->
## Inside the board

[board_pattern_drive_motor](../board_pattern_drive_motor/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_status_power](../functional_block_indicator_status_power/README.md) | LED1, R11 |
| [Capacitor](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C4 |
| [Capacitors · VBB](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C2, C3 |
| [Rail bias](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R10 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R9 |
| [Rail bias](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R3 |
| [Rail bias](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R6 |
| [Rail bias](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R4 |
| [Rail bias](oomp_normalized/presentation/modules/B10.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R7 |
| [Rail bias](oomp_normalized/presentation/modules/B11.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R5 |
| [Rail bias](oomp_normalized/presentation/modules/B12.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R8 |
| [Resistor](oomp_normalized/presentation/modules/B13.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R1 |
| [Resistor](oomp_normalized/presentation/modules/B14.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R2 |
| [Strap](oomp_normalized/presentation/modules/B15.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) | SJ1 |
| [Header](oomp_normalized/presentation/modules/B16.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL5 |
| [Header](oomp_normalized/presentation/modules/B17.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H4 |
| [Header](oomp_normalized/presentation/modules/B18.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL4 |
| [Header](oomp_normalized/presentation/modules/B19.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H2 |
| [Header](oomp_normalized/presentation/modules/B20.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL2 |
| [Header](oomp_normalized/presentation/modules/B21.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H1 |
| [Header](oomp_normalized/presentation/modules/B22.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL1 |
| [Header](oomp_normalized/presentation/modules/B23.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL6 |
| [Header](oomp_normalized/presentation/modules/B24.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP3 |
| [Header](oomp_normalized/presentation/modules/B25.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP1 |
| [Header](oomp_normalized/presentation/modules/B26.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | JP2 |
| [Header](oomp_normalized/presentation/modules/B27.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H3 |
| [Header](oomp_normalized/presentation/modules/B28.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | SL3 |
| [Switch](oomp_normalized/presentation/modules/B29.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | S1 |
| [Switch](oomp_normalized/presentation/modules/B30.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | S2 |
| [Debug port](oomp_normalized/presentation/modules/B31.svg) | [functional_block_programming_debug_port](../functional_block_programming_debug_port/README.md) | H5 |
| [Reset](oomp_normalized/presentation/modules/B32.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) | S3 |
| [Device](oomp_normalized/presentation/modules/B33.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | IC1 |
| [Device](oomp_normalized/presentation/modules/B34.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | IC2 |
| [Device](oomp_normalized/presentation/modules/B35.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | H7 |
| [Device](oomp_normalized/presentation/modules/B36.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | H8 |
| [Device](oomp_normalized/presentation/modules/B37.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | H6 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 513ca434df](https://github.com/freetronics/HBridge/tree/513ca434df26c22a266fbe51feac1d4b3597745b) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 22 placements, 0 missing models and 0 placements to review. 16 footprints remain unmatched.

Original design from [freetronics/HBridge](https://github.com/freetronics/HBridge). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.markdown](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/upstream/1-README.markdown) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/upstream/4-License_TAPR.txt)

Hardware notice · [TAPR-OHL-1.0](../../config/part_details/oomp_project_github_freetronics_hbridge_hbridge_current/original/working.sch#L7601) · Design text. Local review only. Confirm attribution, version, changes and notification terms before distribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including A4954. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 187 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
