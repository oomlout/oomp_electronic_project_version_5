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
