# Hardware/Qwiic Micro/SparkFun_Pressure_Sensor_BMP581_Qwiic_Micro

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **12 of 12 eligible references (100.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0402_red`](https://oom.lt/electronic_led_0402_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp581`](https://oom.lt/electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp581) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Pressure_Sensor_BMP581)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [atmospheric_pressure](../../navigation/board_pattern/sensor/environmental/atmospheric_pressure/README.md) / [example_0013](../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Pressure Sensor BMP581 Qwiic Micro modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0432/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0104/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0197/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0343/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0385/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0391/README.md) |

[I²C · JST](#circuit-1) | [Pullups · I²C](#circuit-2) | [Indicator](#circuit-3) | [Environmental sensor](#circuit-4) | [Rail bias](#circuit-5) | [Address](#circuit-6) | [Data only header](#circuit-7) | [Return only header](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0098](../functional_block_connector_i2c_qwiic/example/example_0098/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0206](../functional_block_communication_i2c_pullups/example/example_0206/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · JP2 I2C (unmatched) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0248](../functional_block_indicator_status_power/example/example_0248/README.md) | [D1 RED](https://oom.lt/electronic_led_0402_red) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · JP3 LED (unmatched) |

<a name="circuit-4"></a>
### Environmental sensor · U1 · BMP581

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp581](../../navigation/functional_block/sensor/environmental/bmp581/README.md) / [example_0002](../functional_block_sensor_environmental_bmp581/example/example_0002/README.md)<br>↳ Local bypass · C1 0.1uF · VDD to GND | [U1 BMP581](https://oom.lt/electronic_ic_sensor_barometric_pressure_lga_10_bosch_sensortec_bmp581) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1395](../functional_block_analog_rail_bias/example/example_1395/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B6 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1396](../functional_block_analog_rail_bias/example/example_1396/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-6"></a>
### Address · JP1 · ADR

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0194](../functional_block_configuration_address/example/example_0194/README.md) | JP1 ADR (unmatched) |

<a name="circuit-7"></a>
### Data only header · J2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Data only header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1805](../functional_block_connector_header/example/example_1805/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J2 CONN_01_1MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### Return only header · J3 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Return only header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1806](../functional_block_connector_header/example/example_1806/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [J3 CONN_01_1MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Test contacts · 4 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0717](../functional_block_test_contact/example/example_0717/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B11 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0758](../functional_block_test_contact/example/example_0758/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B12 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0715](../functional_block_test_contact/example/example_0715/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B13 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0716](../functional_block_test_contact/example/example_0716/README.md) | TP4 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 42 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
