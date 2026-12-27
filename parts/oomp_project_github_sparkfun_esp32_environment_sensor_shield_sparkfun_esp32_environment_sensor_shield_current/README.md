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
