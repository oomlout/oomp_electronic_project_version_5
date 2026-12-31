# soil-moisture-sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ron_mc_kay_capacitive_soil_moisture_sensor_soil_moisture_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ron_mc_kay_capacitive_soil_moisture_sensor_soil_moisture_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **10 of 19 eligible references (52.6%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_510000_ohm`](https://oom.lt/electronic_resistor_0805_510000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery_Cell | MyFootprints:BatteryHolder_Keystone_597_591_2AAA_3V | No supported OOMP component family could be inferred. |
| C3 | 220uF | Capacitor_SMD:CP_Elec_6.3x7.7 | Component family was inferred, but package size was not. |
| D1 | D_Schottky | Diode_SMD:D_SOD-323_HandSoldering | Component family was inferred, but package size was not. |
| Sensor1 | Conn_01x01 | MyFootprints:Capacitive_Soil_Moisture_Sensor | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | MyFootprints:Button_2P_TS-1088-AR02016 | No supported OOMP component family could be inferred. |
| U1 | ATmega328P-AU | Package_QFP:TQFP-32_7x7mm_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | NRF24L01_Breakout | local_footprints:NRF24L01-SMD | No supported OOMP component family could be inferred. |
| U3 | ATSHA204A | Package_TO_SOT_SMD:SOT-23_Handsoldering | No supported OOMP component family could be inferred. |
| Y1 | Resonator | MyFootprints:ceramik_resonator_murata_CSTCE8M00G52-R0 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RonMcKay/capacitive-soil-moisture-sensor)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_moisture_soil](../board_pattern_sensor_moisture_soil/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [ATmega328P-AU](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_atmega328](../functional_block_controller_microcontroller_atmega328/README.md) | U1 |
| [Capacitor](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C2 |
| [Capacitors · +BATT](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C4, C3 |
| [Diode](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D1 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R2 |
| [Resistor](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R1 |
| [Resistor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R4 |
| [Crystal](oomp_normalized/presentation/modules/B9.svg) | [functional_block_clock_crystal](../functional_block_clock_crystal/README.md) | Y1 |
| [Radio](oomp_normalized/presentation/modules/B10.svg) | [functional_block_communication_radio](../functional_block_communication_radio/README.md) | U2 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J2 |
| [Switch](oomp_normalized/presentation/modules/B13.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | SW1 |
| [Reset bias](oomp_normalized/presentation/modules/B14.svg) | [functional_block_programming_reset_bias](../functional_block_programming_reset_bias/README.md) | R3 |
| [Device](oomp_normalized/presentation/modules/B15.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U3 |
| [Device](oomp_normalized/presentation/modules/B16.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | BT1 |
| [Device](oomp_normalized/presentation/modules/B17.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | Sensor1 |

[Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [AVR ISP](oomp_normalized/presentation/classifications/connector_standard_programming_avr_isp.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [In-system programming](oomp_normalized/presentation/classifications/interface_programming_isp.svg)

[Source at d252a7cbcb](https://github.com/RonMcKay/capacitive-soil-moisture-sensor/tree/d252a7cbcbff4727b947b9d368cec6be50aa740a) · [Source manifest](../../config/part_details/oomp_project_github_ron_mc_kay_capacitive_soil_moisture_sensor_soil_moisture_sensor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 9 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [RonMcKay/capacitive-soil-moisture-sensor](https://github.com/RonMcKay/capacitive-soil-moisture-sensor). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_ron_mc_kay_capacitive_soil_moisture_sensor_soil_moisture_sensor_current/original/upstream/1-README.md)

Hardware notice · [CERN-OHL-P-2.0](../../config/part_details/oomp_project_github_ron_mc_kay_capacitive_soil_moisture_sensor_soil_moisture_sensor_current/original/upstream/1-README.md#L103) · Project and CAD title block.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including SENSOR-IN. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
