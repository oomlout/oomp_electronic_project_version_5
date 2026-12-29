# Hardware/weather-bit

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

OOMP matched **19 of 32 eligible references (59.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 89 other references. The PCB contains 91 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J8 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) | Vertical Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1, R10, R11 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7, R8, R9 | 6 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280`](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D5 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| J2 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| J3 | RJ11 | RJ11-6 | No supported OOMP component family could be inferred. |
| J4 | CONN_03SCREW_LOCK | SCREWTERMINAL-3.5MM-3_LOCK.007S | Component family was inferred, but package size was not. |
| J5 | CONN_03SCREW_LOCK | SCREWTERMINAL-3.5MM-3_LOCK.007S | Component family was inferred, but package size was not. |
| J9 | 1X04_SMD_STRAIGHT_COMBO | 1X04_SMD_VERTICAL_COMBO | PCB pad count or mounting type conflicts with the inferred part. |
| J10 | SMD | 6_PIN_SERIAL_TARGET_SIDE_VERT_SMT | No supported OOMP component family could be inferred. |
| U2 | micro:bit | MICRO_BIT-RA_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Micro_Bit_Weather_Bit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [weather](../../navigation/board_pattern/sensor/environmental/weather/README.md) / [example_0001](../board_pattern_sensor_environmental_weather/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="weather bit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0298/README.md) · [UART](../interface_digital_uart/example/example_0153/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0071/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0263/README.md) |

[I²C · JST](#circuit-1) | [Environmental sensor](#circuit-2) | [Diode](#circuit-3) | [Rail bias](#circuit-4) | [Mode bias](#circuit-5) | [Resistor](#circuit-6) | [Contact](#circuit-7) | [Rain meter](#circuit-8) | [Serial target](#circuit-9) | [Power and data header](#circuit-10) | [Data only header](#circuit-11) | [Test contacts](#circuit-12) | [micro:bit host](#circuit-13)

<a name="circuit-1"></a>
### I²C · JST · J8 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0075](../functional_block_connector_i2c_qwiic/example/example_0075/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J8 Qwiic (vertical)](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_vertical_4_pin_jst_bm04b_srss_tb) · J9 1X04_SMD_STRAIGHT_COMBO (unmatched) |

<a name="circuit-2"></a>
### Environmental sensor · U1 · BME280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [example_0012](../functional_block_sensor_environmental_bme280/example/example_0012/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND<br>↳ Local bypass · C2 0.1uF · 3.3V to GND | [U1 BME280](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Diode · 6 × 250mA/100V

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0403](../functional_block_analog_diode/example/example_0403/README.md) | D1 250mA/100V (unmatched) |
| [B4 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0404](../functional_block_analog_diode/example/example_0404/README.md) | D2 250mA/100V (unmatched) |
| [B5 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0405](../functional_block_analog_diode/example/example_0405/README.md) | D3 250mA/100V (unmatched) |
| [B6 · Diode · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0406](../functional_block_analog_diode/example/example_0406/README.md) | D4 250mA/100V (unmatched) |
| [B7 · Diode · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0407](../functional_block_analog_diode/example/example_0407/README.md) | D5 250mA/100V (unmatched) |
| [B8 · Diode · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0408](../functional_block_analog_diode/example/example_0408/README.md) | D6 250mA/100V (unmatched) |

<a name="circuit-4"></a>
### Rail bias · 3 × 1k · 2 × 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1228](../functional_block_analog_rail_bias/example/example_1228/README.md) | [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1224](../functional_block_analog_rail_bias/example/example_1224/README.md) | [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1225](../functional_block_analog_rail_bias/example/example_1225/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1226](../functional_block_analog_rail_bias/example/example_1226/README.md) | [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B14 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1227](../functional_block_analog_rail_bias/example/example_1227/README.md) | [R11 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-5"></a>
### Mode bias · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Mode bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode_bias](../../navigation/functional_block/configuration/mode_bias/README.md) / [example_0004](../functional_block_configuration_mode_bias/example/example_0004/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-6"></a>
### Resistor · 3 × 1k

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0709](../functional_block_analog_resistor/example/example_0709/README.md) | [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B16 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0710](../functional_block_analog_resistor/example/example_0710/README.md) | [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0711](../functional_block_analog_resistor/example/example_0711/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-7"></a>
### Contact · 2 × CONN_03SCREW_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0141](../functional_block_connector_contact/example/example_0141/README.md) | J4 CONN_03SCREW_LOCK (unmatched) |
| [B19 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0142](../functional_block_connector_contact/example/example_0142/README.md) | J5 CONN_03SCREW_LOCK (unmatched) |

<a name="circuit-8"></a>
### Rain meter · 2 × RJ11

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Rain meter · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0012](../functional_block_connector_modular/example/example_0012/README.md) | J2 RJ11 (unmatched) |
| [B21 · Wind meter · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0013](../functional_block_connector_modular/example/example_0013/README.md) | J3 RJ11 (unmatched) |

<a name="circuit-9"></a>
### Serial target · J10 · SMD

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Serial target · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [example_0006](../functional_block_connector_serial/example/example_0006/README.md) | J10 SMD (unmatched) |

<a name="circuit-10"></a>
### Power and data header · J6 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power and data header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1776](../functional_block_connector_header/example/example_1776/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J6 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-11"></a>
### Data only header · J7 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Data only header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1777](../functional_block_connector_header/example/example_1777/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J7 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-12"></a>
### Test contacts · 12 × TEST-POINTTP_15TH_THRU · 6 × TEST-POINT3X4

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0697](../functional_block_test_contact/example/example_0697/README.md) | TP10 TEST-POINT3X4 (unmatched) |
| [B26 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0698](../functional_block_test_contact/example/example_0698/README.md) | TP11 TEST-POINT3X4 (unmatched) |
| [B27 · Test contacts · TP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0699](../functional_block_test_contact/example/example_0699/README.md) | TP12 TEST-POINT3X4 (unmatched) |
| [B28 · Test contacts · TP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0700](../functional_block_test_contact/example/example_0700/README.md) | TP15 TEST-POINT3X4 (unmatched) |
| [B29 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0701](../functional_block_test_contact/example/example_0701/README.md) | TP6 TEST-POINT3X4 (unmatched) |
| [B30 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0702](../functional_block_test_contact/example/example_0702/README.md) | TP7 TEST-POINT3X4 (unmatched) |
| [B31 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0703](../functional_block_test_contact/example/example_0703/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B32 · Test contacts · TP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0704](../functional_block_test_contact/example/example_0704/README.md) | TP13 TEST-POINTTP_15TH_THRU (unmatched) |
| [B33 · Test contacts · TP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0705](../functional_block_test_contact/example/example_0705/README.md) | TP14 TEST-POINTTP_15TH_THRU (unmatched) |
| [B34 · Test contacts · TP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0706](../functional_block_test_contact/example/example_0706/README.md) | TP16 TEST-POINTTP_15TH_THRU (unmatched) |
| [B35 · Test contacts · TP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0706](../functional_block_test_contact/example/example_0706/README.md) | TP17 TEST-POINTTP_15TH_THRU (unmatched) |
| [B36 · Test contacts · TP19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0707](../functional_block_test_contact/example/example_0707/README.md) | TP19 TEST-POINTTP_15TH_THRU (unmatched) |
| [B37 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0706](../functional_block_test_contact/example/example_0706/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B38 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0708](../functional_block_test_contact/example/example_0708/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
| [B39 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0709](../functional_block_test_contact/example/example_0709/README.md) | TP4 TEST-POINTTP_15TH_THRU (unmatched) |
| [B40 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0710](../functional_block_test_contact/example/example_0710/README.md) | TP5 TEST-POINTTP_15TH_THRU (unmatched) |
| [B41 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0711](../functional_block_test_contact/example/example_0711/README.md) | TP8 TEST-POINTTP_15TH_THRU (unmatched) |
| [B42 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0712](../functional_block_test_contact/example/example_0712/README.md) | TP9 TEST-POINTTP_15TH_THRU (unmatched) |

<a name="circuit-13"></a>
### micro:bit host · U2 · micro:bit

| Circuit and taxonomy | Components |
|---|---|
| [B43 · micro:bit host · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [microbit](../../navigation/functional_block/connector/host/microbit/README.md) / [example_0002](../functional_block_connector_host_microbit/example/example_0002/README.md) | U2 micro:bit (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J10 DTR lands share package copper, no external DTR net. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

43 blocks · 148 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

J10 DTR lands share package copper, no external DTR net. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
