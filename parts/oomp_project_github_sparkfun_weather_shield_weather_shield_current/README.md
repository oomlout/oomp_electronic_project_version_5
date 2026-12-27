# Hardware/Weather Shield_V12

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

OOMP matched **26 of 45 eligible references (57.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R11, R12, R13, R14, R15, R16 | 9 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R9, R17 | 6 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_3900_ohm`](https://oom.lt/electronic_resistor_0603_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C13 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D5 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D7 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D9 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| J1 | GP-735 | GP-635T | No supported OOMP component family could be inferred. |
| JP9-DNP0 | RJ11-RAIN | RJ11-6 | No supported OOMP component family could be inferred. |
| JP10-DNP0 | RJ11-WIND | RJ11-6 | No supported OOMP component family could be inferred. |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| U3 | ALS-PT19 | ALS-PT19 | No supported OOMP component family could be inferred. |
| U4 | MPL3115A2LGA8 | LGA8 | No supported OOMP component family could be inferred. |
| U5 | SI7021 | SI7021 | No supported OOMP component family could be inferred. |
| U6 | 3.3V/150mA | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Weather_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_weather_shield_weather_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_shield](../../navigation/board_pattern/sensor_shield/README.md) / [i2c](../../navigation/board_pattern/sensor_shield/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_shield/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Weather Shield modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Protection](#protection-blocks) | [Indicator](#indicator-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Battery monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [voltage_divider](../../navigation/functional_block/analog/voltage_divider/README.md) / [sparkfun](../../navigation/functional_block/analog/voltage_divider/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/analog/voltage_divider/sparkfun/spar_59aae8/README.md) | [R8 3.9K](https://oom.lt/electronic_resistor_0603_3900_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_59aae8/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8_b15/README.md) | [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B16 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8_b16](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8_b16/README.md) | [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8_b17](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8_b17/README.md) | [R16 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8_b18](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8_b18/README.md) | [R17 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_59aae8_b19](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_59aae8_b19/README.md) | [R9 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_59aae8/README.md) | [D5 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D6 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_59aae8_b3](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_59aae8_b3/README.md) | [D7 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D8 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Weather input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [sparkfun](../../navigation/functional_block/protection/transient_suppression/sparkfun/README.md) / [spar_59aae8_b4](../../navigation/functional_block/protection/transient_suppression/sparkfun/spar_59aae8_b4/README.md) | [D9 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D10 250mA/100V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/indicator/activity/sparkfun/spar_59aae8/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_59aae8_b6](../../navigation/functional_block/indicator/activity/sparkfun/spar_59aae8_b6/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_59aae8/README.md) | Q1 200mA/50V (unmatched) · [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_59aae8_b8](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_59aae8_b8/README.md) | Q2 200mA/50V (unmatched) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 3.3V/150mA](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_59aae8/README.md) | U6 3.3V/150mA (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C14 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7342c3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7342c3/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · MPL3115A2LGA8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mpl3115a2](../../navigation/functional_block/sensor/environmental/mpl3115a2/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/mpl3115a2/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/sensor/environmental/mpl3115a2/sparkfun/spar_59aae8/README.md) | U4 MPL3115A2LGA8 (unmatched) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · SI7021](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [si7021](../../navigation/functional_block/sensor/environmental/si7021/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/si7021/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/sensor/environmental/si7021/sparkfun/spar_59aae8/README.md) | U5 SI7021 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · ALS-PT19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [alspt19](../../navigation/functional_block/sensor/optical/alspt19/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/alspt19/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/sensor/optical/alspt19/sparkfun/spar_59aae8/README.md) | U3 ALS-PT19 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/configuration/strap/sparkfun/spar_59aae8/README.md) | JP1 JUMPER-PAD-2-NO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/connector/arduino/sparkfun/spar_59aae8/README.md) | U1 ARDUINO_R3_SHIELD (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/connector/contact/sparkfun/spar_59aae8/README.md) | J1 GP-735 (unmatched) |
| [B23 · Backup rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/connector/header/sparkfun/spar_59aae8/README.md) | [JP2 External Batt Bckup](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B24 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/connector/modular/sparkfun/spar_59aae8/README.md) | JP9-DNP0 RJ11-RAIN (unmatched) |
| [B25 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [sparkfun](../../navigation/functional_block/connector/modular/sparkfun/README.md) / [spar_59aae8_b25](../../navigation/functional_block/connector/modular/sparkfun/spar_59aae8_b25/README.md) | JP10-DNP0 RJ11-WIND (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_59aae8](../../navigation/functional_block/input/switch/sparkfun/spar_59aae8/README.md) | S2 DPDT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R8 and R7 divide VIN for BATT_LVL. Check the optional wind and rain sockets and S2 GPS routing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 150 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B21) | Arduino weather sensors | HV_SCL, HV_SDA and serial pairs accompany light, wind, rain and battery sensing. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Backup rail | V_BATT and ground share the backup contacts. |
<!-- catalogue-blocks:end -->
