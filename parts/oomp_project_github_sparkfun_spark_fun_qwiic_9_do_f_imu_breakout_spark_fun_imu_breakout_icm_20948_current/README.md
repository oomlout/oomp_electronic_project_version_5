# Hardware/SparkFun_IMU_Breakout_ICM-20948

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **30 of 41 eligible references (73.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 94 other references. The PCB contains 104 footprints. The last render placed 26 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, R21, R22, R23, R24, R25 | 16 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q2 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q4 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q6 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q8 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q10 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q12 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q14 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q16 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| TP1 | 1.8V | PAD.03X.03 | No supported OOMP component family could be inferred. |
| U2 | 9DoF IMU | QFN24-3X3 | No supported OOMP component family could be inferred. |
| U3 | 1.8V/100mA | SC70 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_9DoF_IMU_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun IMU Breakout ICM 20948 modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Test](#test-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · IMU and bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [icm20948](../../navigation/functional_block/sensor/motion/icm20948/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/icm20948/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/sensor/motion/icm20948/sparkfun/spar_97405e/README.md) | U2 9DoF IMU (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Qwiic ports](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_97405e/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B12 · IMU host bus options](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/connector/header/sparkfun/spar_97405e/README.md) | [J3 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · IMU auxiliary bus and timing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_97405e_b13](../../navigation/functional_block/connector/header/sparkfun/spar_97405e_b13/README.md) | [J4 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Primary bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_channel](../../navigation/functional_block/level_translation/mosfet/dual_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/spar_97405e/README.md) | Q6 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q8 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R14 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R16 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B4 · Auxiliary bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_channel](../../navigation/functional_block/level_translation/mosfet/dual_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/README.md) / [spar_97405e_b4](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/spar_97405e_b4/README.md) | Q10 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q12 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R18 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R20 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B5 · CS and AD0/SDO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_channel](../../navigation/functional_block/level_translation/mosfet/dual_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/README.md) / [spar_97405e_b5](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/spar_97405e_b5/README.md) | Q2 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q4 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R10 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R12 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R11 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R13 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |
| [B6 · FSYNC and INT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_channel](../../navigation/functional_block/level_translation/mosfet/dual_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/README.md) / [spar_97405e_b6](../../navigation/functional_block/level_translation/mosfet/dual_channel/sparkfun/spar_97405e_b6/README.md) | Q14 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q16 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R22 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R24 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R23 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R25 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Auxiliary pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_97405e/README.md) | [R19 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R21 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · JP3 AUX (unmatched) |
| [B8 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_97405e_b8](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_97405e_b8/README.md) | [R15 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R17 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · JP4 I2C PU (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/indicator/status/power/sparkfun/spar_97405e/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R9 220](https://oom.lt/electronic_resistor_0603_220_ohm) · JP5 LED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 1.8V/100mA](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sp6214](../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sp6214/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/power_supply/linear_regulator/sp6214/sparkfun/spar_97405e/README.md) | U3 1.8V/100mA (unmatched) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/configuration/address/sparkfun/spar_97405e/README.md) | JP2 ADR (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_97405e](../../navigation/functional_block/test/contact/sparkfun/spar_97405e/README.md) | TP1 1.8V (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3 combines the primary bus with CS and AD0/SDO for SPI. The sheet excludes SPI with JP2 grounded. J4 carries the auxiliary I2C pair, FSYNC and INT. All eight MOSFET gates share 1.8V. JP3 and JP4 control separate VIN pull-up pairs. J3 and J4 are marked NO_POP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B12) | IMU host bus options | SCL/SCLK and SDA/SDI share J1 and J2. AD0/SDO and CS complete the SPI option. Grounding AD0 via JP2 precludes SPI per sheet. VIN and GND are exposed. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B13) | IMU auxiliary bus and timing | AUX_DA and AUX_CL reach U2 via Q10 and Q12 with JP3 pull-up options. FSYNC and INT use Q14 and Q16. VIN and GND are present. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J3.5 | AD0/SDO_VIN | JP2.2, Q4.3 (D) | R13 2.2k to VIN | 10.74 |
| J3.4 | SCL/SCLK_VIN | J1.4, J2.4, Q6.3 (D) | R15 2.2k to Net-(JP4-Pad3) | 41.34 |
| J3.3 | SDA/SDI_VIN | J1.3, J2.3, Q8.3 (D) | R17 2.2k to Net-(JP4-Pad1) | 40.94 |
| J3.6 | ~{CS}_VIN | Q2.3 (D) | R11 2.2k to VIN | 7.20 |
| J4.5 | AUX_CL_VIN | Q12.3 (D) | R21 2.2k to Net-(JP3-Pad1) | 7.10 |
| J4.4 | AUX_DA_VIN | Q10.3 (D) | R19 2.2k to Net-(JP3-Pad3) | 7.10 |
| J4.3 | FSYNC_VIN | Q14.3 (D) | R23 2.2k to VIN | 7.10 |
| J4.2 | INT_VIN | Q16.3 (D) | R25 2.2k to VIN | 6.99 |
<!-- catalogue-blocks:end -->
