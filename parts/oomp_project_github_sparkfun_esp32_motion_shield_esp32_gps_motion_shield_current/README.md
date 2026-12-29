# Hardware/ESP32_GPS_Motion_Shield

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

OOMP matched **21 of 25 eligible references (84.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4, C5, C6 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R9, R10, R11, R12 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ESP32_THING_WO_ANT_KEEPOUT | ESP32_THING_NO_ANT | No supported OOMP component family could be inferred. |
| J2 | MICRO-SD_CARD_SOCKET | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J6 | 3-PIN SMD | JST-3-SMD | Component family was inferred, but package size was not. |
| U1 | LSM9DS1 | LGA-24-3.5X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_Motion_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [imu](../../navigation/board_pattern/sensor/motion/imu/README.md) / [nine_axis](../../navigation/board_pattern/sensor/motion/imu/nine_axis/README.md) / [example_0011](../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32 GPS Motion Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0456/README.md) · [UART](../interface_digital_uart/example/example_0242/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0208/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0355/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0399/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0411/README.md) |

[Activity](#circuit-1) | [Pullups · I²C](#circuit-2) | [Motion sensor](#circuit-3) | [Capacitor](#circuit-4) | [Address bias](#circuit-5) | [Rail bias](#circuit-6) | [UART header](#circuit-7) | [GPIO header](#circuit-8) | [Power and data header](#circuit-9) | [Power and data · JST](#circuit-10) | [Removable](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### Activity · D1 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0613](../functional_block_indicator_activity/example/example_0613/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

<a name="circuit-2"></a>
### Pullups · I²C · R13 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0210](../functional_block_communication_i2c_pullups/example/example_0210/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### Motion sensor · U1 · LSM9DS1

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm9ds1](../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) / [example_0004](../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND<br>↳ Local bypass · C5 0.1uF · 3.3V to GND<br>↳ Local bypass · C8 10uF · 3.3V to GND | U1 LSM9DS1 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · 0.1uF · 10nF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1193](../functional_block_analog_capacitor/example/example_1193/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B5 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1194](../functional_block_analog_capacitor/example/example_1194/README.md) | [C7 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-5"></a>
### Address bias · 2 × 100K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0064](../functional_block_configuration_address_bias/example/example_0064/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B7 · Address bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0065](../functional_block_configuration_address_bias/example/example_0065/README.md) | [R7 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-6"></a>
### Rail bias · 7 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1412](../functional_block_analog_rail_bias/example/example_1412/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1418](../functional_block_analog_rail_bias/example/example_1418/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1413](../functional_block_analog_rail_bias/example/example_1413/README.md) | [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1414](../functional_block_analog_rail_bias/example/example_1414/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1415](../functional_block_analog_rail_bias/example/example_1415/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1416](../functional_block_analog_rail_bias/example/example_1416/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1417](../functional_block_analog_rail_bias/example/example_1417/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### UART header · J4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · UART header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2069](../functional_block_connector_header/example/example_2069/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J4 CONN_04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### GPIO header · 2 × 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2070](../functional_block_connector_header/example/example_2070/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J1 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B17 · GPIO header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2071](../functional_block_connector_header/example/example_2071/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J3 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-9"></a>
### Power and data header · B1 · 40 pads

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power and data header · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [esp32](../../navigation/functional_block/connector/host/esp32/README.md) / [example_0003](../functional_block_connector_host_esp32/example/example_0003/README.md)<br>B1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) | B1 ESP32_THING_WO_ANT_KEEPOUT (unmatched) |

<a name="circuit-10"></a>
### Power and data · JST · J6 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power and data · JST · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0101](../functional_block_connector_jst/example/example_0101/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | J6 3-PIN SMD (unmatched) |

<a name="circuit-11"></a>
### Removable · J2 · MICRO-SD_CARD_SOCKET

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Removable · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0081](../functional_block_memory_removable/example/example_0081/README.md) | J2 MICRO-SD_CARD_SOCKET (unmatched) |

<a name="circuit-12"></a>
### Test contacts · 5 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0759](../functional_block_test_contact/example/example_0759/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B22 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0760](../functional_block_test_contact/example/example_0760/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B23 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0761](../functional_block_test_contact/example/example_0761/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B24 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0762](../functional_block_test_contact/example/example_0762/README.md) | TP4 TEST-POINT3 (unmatched) |
| [B25 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=713a8d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0763](../functional_block_test_contact/example/example_0763/README.md) | TP5 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

GPS serial is on 16/17. U1 uses I²C and the microSD uses SPI.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 164 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | GPS_RX/TX reach B1. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B16) | Host controls | GPS_LED, SD_CD and SD_CS reach B1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B17) | Host buses | GPS serial, SCL/SDA and SD_DI/DO/SCK share the row. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B18) | ESP32 sensor, GPS and card I/O | SCL and SDA share the rows with GPS_RX, GPS_TX, SD_CS, SD_CD, SD_SCK, SD_DI and SD_DO. |
<!-- catalogue-blocks:end -->
