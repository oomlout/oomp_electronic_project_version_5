# Hardware/SparkFun_MAX30101_Qwiic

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

OOMP matched **26 of 32 eligible references (81.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C8 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5, C7 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J5 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_750000_ohm`](https://oom.lt/electronic_resistor_0603_750000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15, R16, R17 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 2.2μH | 0806 | Component family was inferred, but package size was not. |
| Q6 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q8 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| U1 | 1.8V/100mA | SC70 | No supported OOMP component family could be inferred. |
| U2 | MAX30101EFD | 14_PIN_OESIP | No supported OOMP component family could be inferred. |
| U3 | PAM2401 | MSOP8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Photodetector_Breakout_MAX30101_Qwiic)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun MAX30101 Qwiic modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LED rail boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/sparkfun/spar_733f16/README.md) | U3 PAM2401 (unmatched) · L1 2.2μH (unmatched) · [R1 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B5 · 1.8V/100mA](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sp6214](../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sp6214/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/power_supply/linear_regulator/sp6214/sparkfun/spar_733f16/README.md) | U1 1.8V/100mA (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_381743_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_381743_b13/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_i2c/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/level_translation/mosfet/dual_i2c/sparkfun/spar_733f16/README.md) | Q6 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q8 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R14 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R15 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R16 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R17 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP4 I2C PU (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_31610c](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_31610c/README.md) | [J3 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J5 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Logic supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/connector/header/sparkfun/spar_733f16/README.md) | [J2 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Sensor alert](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_abdced](../../navigation/functional_block/connector/header/sparkfun/spar_abdced/README.md) | [J4 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_473c61](../../navigation/functional_block/indicator/status/power/sparkfun/spar_473c61/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 LED (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · MAX30101EFD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [max30101](../../navigation/functional_block/sensor/optical/max30101/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/max30101/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/sensor/optical/max30101/sparkfun/spar_733f16/README.md) | U2 MAX30101EFD (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/analog/resistor/sparkfun/spar_733f16/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_733f16](../../navigation/functional_block/configuration/strap/sparkfun/spar_733f16/README.md) | JP2 INT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MAX30101 VDD uses 1.8V while both LED supply contacts use boosted 5V. Q6 and Q8 translate the bus. JP2 selects INT bias.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 90 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B3) | Optical bus | SCL and SDA reach Q6 and Q8 on the 3.3V side. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | Logic supply | 1.8V reaches U2 VDD and both MOSFET gates. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B10) | Sensor alert | INT reaches U2 and R5 toward JP2. |
<!-- catalogue-blocks:end -->
