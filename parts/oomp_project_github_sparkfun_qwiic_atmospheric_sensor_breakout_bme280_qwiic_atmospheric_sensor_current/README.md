# Hardware/Qwiic_Atmospheric_Sensor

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

OOMP matched **14 of 16 eligible references (87.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H4 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280`](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J2 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Atmospheric_Sensor_Breakout_BME280)

<!-- oomp:blocks:start -->
## Functional blocks

[Board pattern](../board_pattern_sensor_environmental_multi_parameter/example/example_0004/README.md) · [Interactive comparison](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/functional_blocks.html) · [Component details](oomp_normalized/presentation/functional_block_details.pdf)

[<img src="oomp_normalized/presentation/functional_blocks.png" width="680" alt="Functional block diagram">](oomp_normalized/presentation/functional_blocks.pdf)

U1 shares both bus lines with J1, J2 and J3, while J4 exposes chip select and SDO. Verify JP1 to JP4 against the copper and local notes because the mode overview uses conflicting SJ labels.
<!-- oomp:blocks:end -->

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0004](../board_pattern_sensor_environmental_multi_parameter/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun Qwiic BME280 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0409/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0099/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0055/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0187/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0323/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0360/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0367/README.md) |

[I²C · JST](#circuit-1) | [Environmental sensor](#circuit-2) | [CS and address](#circuit-3) | [Pullups · I²C](#circuit-4) | [Power light](#circuit-5) | [Data only header](#circuit-6)

<a name="circuit-1"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0001](../functional_block_connector_i2c_qwiic/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J1 QWIIC (unmatched) · J2 QWIIC (unmatched) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Environmental sensor · U1 · BME280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [example_0009](../functional_block_sensor_environmental_bme280/example/example_0009/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND<br>↳ Local bypass · C2 0.1uF · 3.3V to GND | [U1 BME280](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### CS and address · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CS and address · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [cs_address](../../navigation/functional_block/communication/handshake/cs_address/README.md) / [example_0004](../functional_block_communication_handshake_cs_address/example/example_0004/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP2 EN I2C MODE (unmatched) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP3 EN ADR PU (unmatched) |

<a name="circuit-4"></a>
### Pullups · I²C · R3 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0094](../functional_block_communication_i2c_pullups/example/example_0094/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP4 JUMPER-SMT_3_2-NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-5"></a>
### Power light · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power light · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0150](../functional_block_indicator_status_power/example/example_0150/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 JUMPER-SMT_2_NC_TRACE_NO-SILK (unmatched) |

<a name="circuit-6"></a>
### Data only header · J4 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=655b72&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [auxiliary](../../navigation/functional_block/connector/header/auxiliary/README.md) / [example_0001](../functional_block_connector_header_auxiliary/example/example_0001/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J4 ](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->
