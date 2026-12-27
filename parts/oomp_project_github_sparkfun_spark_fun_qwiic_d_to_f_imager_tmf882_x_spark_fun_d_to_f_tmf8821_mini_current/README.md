# Hardware/TMF8821_Mini/SparkFun_dToF-TMF8821_Mini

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

OOMP matched **14 of 16 eligible references (87.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| TMF8820 | PROD_ID_NO-PASTE_SILK | PRODUCT_IDENT_NO_SILK | No supported OOMP component family could be inferred. |
| U$1 | TMF882X_TMF8821 | TMF882X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_dToF_Imager-TMF882X)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8821_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun d To F TMF8821 Mini modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TMF8821](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [tmf8821](../../navigation/functional_block/sensor/optical/tmf8821/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/tmf8821/sparkfun/README.md) / [spar_5aad05](../../navigation/functional_block/sensor/optical/tmf8821/sparkfun/spar_5aad05/README.md) | U$1 TMF882X_TMF8821 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_b68908](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_b68908/README.md) | [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J5 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J6 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B7 · Sync and alert](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_02bdc7](../../navigation/functional_block/connector/header/sparkfun/spar_02bdc7/README.md) | [J2 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Enable and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_02bdc7_b8](../../navigation/functional_block/connector/header/sparkfun/spar_02bdc7_b8/README.md) | [J3 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_02bdc7](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_02bdc7/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 I2C_PU (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_02bdc7](../../navigation/functional_block/indicator/status/power/sparkfun/spar_02bdc7/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R6 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · LED0 LED (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Enable pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pullup](../../navigation/functional_block/configuration/enable_pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable_pullup/sparkfun/README.md) / [spar_02bdc7](../../navigation/functional_block/configuration/enable_pullup/sparkfun/spar_02bdc7/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B6 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=892714&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/output_pullup/sparkfun/README.md) / [spar_02bdc7](../../navigation/functional_block/configuration/output_pullup/sparkfun/spar_02bdc7/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U$1 is TMF8821. PRODUCT_IDENT_NO_SILK has isolated artwork lands. J2 and J3 split the controls. Check I2C0 bias links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B2) | Range sensor | SCL and SDA reach the sensor and both Qwiic sockets. I2C0 selects the 2.2k pull-ups. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B7) | Sync and alert | GPIO0/SYNC and INT reach U$1. R1 biases INT high. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | Enable and GPIO | EN and GPIO1 reach U$1. R2 biases EN high. |
<!-- catalogue-blocks:end -->
