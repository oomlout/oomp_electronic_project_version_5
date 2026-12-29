# Hardware/sparkfun_esp32_environment_sensor_shield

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

OOMP matched **31 of 38 eligible references (81.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J9, J10, J11, J12, J13 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R6, R7 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R8, R10 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R9 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280`](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ESP32_THING_WO_ANT_KEEPOUT | ESP32_THING_NO_ANT | No supported OOMP component family could be inferred. |
| J1 | WEATHER_METER-WIND | RJ11-6 | No supported OOMP component family could be inferred. |
| J2 | WEATHER_METER-RAIN | RJ11-6 | No supported OOMP component family could be inferred. |
| J7 | CONN_03SCREW-NS | SCREWTERMINAL-3.5MM-3-NS | Component family was inferred, but package size was not. |
| U2 | CCS811 | LGA10-2.7X4.0MM | No supported OOMP component family could be inferred. |
| U3 | APDS-9301 | CHIPLED-6 | Component family was inferred, but package size was not. |
| U4 | TVS Diode | SOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_Environment_Sensor_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0001](../board_pattern_sensor_environmental_multi_parameter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="sparkfun esp32 environment sensor shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0013/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0002/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0007/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0009/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0007/README.md) |

[Pullups · I²C](#circuit-1) | [Environmental sensor](#circuit-2) | [Environmental sensor](#circuit-3) | [Optical sensor](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Address bias](#circuit-7) | [Resistor](#circuit-8) | [Strap](#circuit-9) | [Address](#circuit-10) | [Power and data header](#circuit-11) | [Host breakout header](#circuit-12) | [I²C header](#circuit-13) | [GPIO header](#circuit-14) | [I²C header](#circuit-15) | [Modular](#circuit-16) | [Terminal](#circuit-17) | [Transient suppression](#circuit-18)

<a name="circuit-1"></a>
### Pullups · I²C · R13 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0115](../functional_block_communication_i2c_pullups/example/example_0115/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP5 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-2"></a>
### Environmental sensor · U1 · BME280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [example_0010](../functional_block_sensor_environmental_bme280/example/example_0010/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND<br>↳ Local bypass · C4 0.1uF · 3.3V to GND | [U1 BME280](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Environmental sensor · U2 · CCS811

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Environmental sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ccs811](../../navigation/functional_block/sensor/environmental/ccs811/README.md) / [example_0004](../functional_block_sensor_environmental_ccs811/example/example_0004/README.md)<br>↳ Local bypass · C2 1.0uF · 3.3V to GND | U2 CCS811 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Optical sensor · U3 · APDS-9301

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Optical sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [apds9301](../../navigation/functional_block/sensor/optical/apds9301/README.md) / [example_0001](../functional_block_sensor_optical_apds9301/example/example_0001/README.md)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND | U3 APDS-9301 (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · 2 × 1.0uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0765](../functional_block_analog_capacitor/example/example_0765/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0766](../functional_block_analog_capacitor/example/example_0766/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Rail bias · 2 × 100k · 2 × 10k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0820](../functional_block_analog_rail_bias/example/example_0820/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0821](../functional_block_analog_rail_bias/example/example_0821/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0822](../functional_block_analog_rail_bias/example/example_0822/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0823](../functional_block_analog_rail_bias/example/example_0823/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0824](../functional_block_analog_rail_bias/example/example_0824/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0825](../functional_block_analog_rail_bias/example/example_0825/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-7"></a>
### Address bias · 2 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0038](../functional_block_configuration_address_bias/example/example_0038/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Address bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0043](../functional_block_configuration_address_bias/example/example_0043/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-8"></a>
### Resistor · 10k · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0460](../functional_block_analog_resistor/example/example_0460/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0461](../functional_block_analog_resistor/example/example_0461/README.md) | R12 DNP (unmatched) |

<a name="circuit-9"></a>
### Strap · JP4 · JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0455](../functional_block_configuration_strap/example/example_0455/README.md) | JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-10"></a>
### Address · 2 × JUMPER-SMT_2_NO_SILK · JUMPER-SMT_3_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Address · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0137](../functional_block_configuration_address/example/example_0137/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B19 · Address · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0145](../functional_block_configuration_address/example/example_0145/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B20 · Address · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0138](../functional_block_configuration_address/example/example_0138/README.md) | JP3 JUMPER-SMT_3_NO_SILK (unmatched) |

<a name="circuit-11"></a>
### Power and data header · 2 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power and data header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1328](../functional_block_connector_header/example/example_1328/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J3 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · Power and data header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1329](../functional_block_connector_header/example/example_1329/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J5 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-12"></a>
### Host breakout header · 4 × 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Host breakout header · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1330](../functional_block_connector_header/example/example_1330/README.md)<br>J10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J10 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B24 · Host breakout header · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1331](../functional_block_connector_header/example/example_1331/README.md)<br>J11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J11 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B25 · Host breakout header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1331](../functional_block_connector_header/example/example_1331/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J12 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B28 · Host breakout header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1330](../functional_block_connector_header/example/example_1330/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J9 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-13"></a>
### I²C header · 20 pads · 2.54 mm · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · I²C header · J13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1332](../functional_block_connector_header/example/example_1332/README.md)<br>J13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J13 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B29 · I²C header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1517](../functional_block_connector_header/example/example_1517/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J8 I2C_STANDARD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-14"></a>
### GPIO header · J4 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1333](../functional_block_connector_header/example/example_1333/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J4 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-15"></a>
### I²C header · B1 · 40 pads

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · I²C header · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [esp32](../../navigation/functional_block/connector/host/esp32/README.md) / [example_0002](../functional_block_connector_host_esp32/example/example_0002/README.md)<br>B1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) | B1 ESP32_THING_WO_ANT_KEEPOUT (unmatched) |

<a name="circuit-16"></a>
### Modular · WEATHER_METER-RAIN · WEATHER_METER-WIND

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Modular · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0008](../functional_block_connector_modular/example/example_0008/README.md) | J2 WEATHER_METER-RAIN (unmatched) |
| [B32 · Modular · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0009](../functional_block_connector_modular/example/example_0009/README.md) | J1 WEATHER_METER-WIND (unmatched) |

<a name="circuit-17"></a>
### Terminal · J7 · CONN_03SCREW-NS

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Terminal · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0156](../functional_block_connector_terminal/example/example_0156/README.md) | J7 CONN_03SCREW-NS (unmatched) |

<a name="circuit-18"></a>
### Transient suppression · U4 · TVS Diode

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Transient suppression · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0023](../functional_block_protection_transient_suppression/example/example_0023/README.md) | U4 TVS Diode (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The light sensor reads APDS-9301 despite ADDR_TSL2561. JP1–3 set addresses. Verify the NTC link.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 258 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B21) | External sensor | EXT_TEMPERATURE or SOIL_MOISTURE reaches B1 with 3.3V and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B22) | External sensor | EXT_TEMPERATURE or SOIL_MOISTURE reaches B1 with 3.3V and ground. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B23) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B24) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B25) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B26) | I²C and control | CCS811 controls and LUX_INT accompany SCL/SDA. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B27) | Weather inputs | Wind, rain, soil and temperature signals reach separate B1 pins. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B28) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B29) | I²C access | SCL/SDA reach the three local sensors. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B30) | ESP32 environment sensors | SCL and SDA accompany soil moisture, wind, rainfall, temperature and sensor controls. |
<!-- catalogue-blocks:end -->
