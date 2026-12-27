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

OOMP matched **30 of 38 eligible references (78.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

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

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | ESP32_THING_WO_ANT_KEEPOUT | ESP32_THING_NO_ANT | No supported OOMP component family could be inferred. |
| J1 | WEATHER_METER-WIND | RJ11-6 | No supported OOMP component family could be inferred. |
| J2 | WEATHER_METER-RAIN | RJ11-6 | No supported OOMP component family could be inferred. |
| J7 | CONN_03SCREW-NS | SCREWTERMINAL-3.5MM-3-NS | Component family was inferred, but package size was not. |
| U1 | BME280 | LGA-8-2.5X2.5 | No supported OOMP component family could be inferred. |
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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_shield](../../navigation/board_pattern/sensor_shield/README.md) / [i2c](../../navigation/board_pattern/sensor_shield/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_shield/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="sparkfun esp32 environment sensor shield modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_14f250/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP5 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · BME280](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/spar_0322ac/README.md) | U1 BME280 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B3 · CCS811](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ccs811](../../navigation/functional_block/sensor/environmental/ccs811/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/spar_0322ac/README.md) | U2 CCS811 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B4 · APDS-9301](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [apds9301](../../navigation/functional_block/sensor/optical/apds9301/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/apds9301/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/sensor/optical/apds9301/sparkfun/spar_0322ac/README.md) | U3 APDS-9301 (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0322ac/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_0322ac_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_0322ac_b6/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac_b10](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac_b10/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac_b11/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac_b12/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac_b13/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0322ac_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0322ac_b14/README.md) | [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/analog/resistor/sparkfun/spar_0322ac/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_0322ac_b16](../../navigation/functional_block/analog/resistor/sparkfun/spar_0322ac_b16/README.md) | R12 DNP (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_0322ac/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_14f250/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/configuration/strap/sparkfun/spar_0322ac/README.md) | JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B18 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/configuration/address/sparkfun/spar_0322ac/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B19 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/configuration/address/sparkfun/spar_14f250/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B20 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_0322ac_b20](../../navigation/functional_block/configuration/address/sparkfun/spar_0322ac_b20/README.md) | JP3 JUMPER-SMT_3_NO_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · External sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac/README.md) | [J3 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · External sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b22](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b22/README.md) | [J5 CONN_03](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B23 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b23](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b23/README.md) | [J10 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B24 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b24](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b24/README.md) | [J11 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B25 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b24](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b24/README.md) | [J12 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B26 · I²C and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b26](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b26/README.md) | [J13 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B27 · Weather inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b27](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b27/README.md) | [J4 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B28 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0322ac_b23](../../navigation/functional_block/connector/header/sparkfun/spar_0322ac_b23/README.md) | [J9 CONN_20NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B29 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1d46a3_b8](../../navigation/functional_block/connector/header/sparkfun/spar_1d46a3_b8/README.md) | [J8 I2C_STANDARD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B30 · Esp32](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [esp32](../../navigation/functional_block/connector/host/esp32/README.md) / [sparkfun](../../navigation/functional_block/connector/host/esp32/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/connector/host/esp32/sparkfun/spar_0322ac/README.md) | B1 ESP32_THING_WO_ANT_KEEPOUT (unmatched) |
| [B31 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/connector/modular/sparkfun/spar_0322ac/README.md) | J2 WEATHER_METER-RAIN (unmatched) |
| [B32 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_0322ac_b32](../../navigation/functional_block/connector/modular/sparkfun/spar_0322ac_b32/README.md) | J1 WEATHER_METER-WIND (unmatched) |
| [B33 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/connector/terminal/sparkfun/spar_0322ac/README.md) | J7 CONN_03SCREW-NS (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Transient suppression](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_0322ac](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_0322ac/README.md) | U4 TVS Diode (unmatched) |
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
