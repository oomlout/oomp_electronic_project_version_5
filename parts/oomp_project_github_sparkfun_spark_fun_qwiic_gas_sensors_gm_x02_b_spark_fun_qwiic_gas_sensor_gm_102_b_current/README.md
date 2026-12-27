# Hardware/GM-102B/SparkFun_Qwiic_Gas_Sensor_GM-102B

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

OOMP matched **19 of 22 eligible references (86.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 75 other references. The PCB contains 64 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_15000_ohm`](https://oom.lt/electronic_resistor_0603_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_68100_ohm`](https://oom.lt/electronic_resistor_0603_68100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | RT9080N-08GJ5 | SparkFun-Semiconductor-Standard:SOT23-5 | No supported OOMP component family could be inferred. |
| IC3 | ADC101C021 | SparkFun-Semiconductor-Standard:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U1 | GM-102B | SparkFun-Sensor:GM-X02 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Gas_Sensors_GM-X02B)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Nitrogen Dioxide Gas Sensor - GM-102B (Qwiic) modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_62133e](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_62133e/README.md) | [J1 Qwiic_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) · [J2 Qwiic_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) · [J3 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_90e492](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_90e492/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP2 I²C (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_4dc7a7](../../navigation/functional_block/indicator/status/power/sparkfun/spar_4dc7a7/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 LED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RT9080N-08GJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/README.md) / [spar_62133e](../../navigation/functional_block/power_supply/linear_regulator/rt9080/sparkfun/spar_62133e/README.md) | IC2 RT9080N-08GJ5 (unmatched) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4dc7a7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4dc7a7/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4dc7a7_b10](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4dc7a7_b10/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · GM-102B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [gm102b](../../navigation/functional_block/sensor/environmental/gm102b/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/gm102b/sparkfun/README.md) / [spar_37de09](../../navigation/functional_block/sensor/environmental/gm102b/sparkfun/spar_37de09/README.md) | U1 GM-102B (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_62133e](../../navigation/functional_block/analog/capacitor/sparkfun/spar_62133e/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_62133e_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_62133e_b7/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Converter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [converter](../../navigation/functional_block/analog/converter/README.md) / [sparkfun](../../navigation/functional_block/analog/converter/sparkfun/README.md) / [spar_62133e](../../navigation/functional_block/analog/converter/sparkfun/spar_62133e/README.md) | IC3 ADC101C021 (unmatched) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_62133e](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_62133e/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_37de09](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_37de09/README.md) | [R6 68.1k](https://oom.lt/electronic_resistor_0603_68100_ohm) |
| [B11 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_37de09](../../navigation/functional_block/analog/resistor/sparkfun/spar_37de09/README.md) | [R1 15k](https://oom.lt/electronic_resistor_0603_15000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_949362](../../navigation/functional_block/configuration/address/sparkfun/spar_949362/README.md) | JP3 ADR0 (unmatched) |
| [B13 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_62133e_b13](../../navigation/functional_block/configuration/address/sparkfun/spar_62133e_b13/README.md) | JP4 ADR1 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
