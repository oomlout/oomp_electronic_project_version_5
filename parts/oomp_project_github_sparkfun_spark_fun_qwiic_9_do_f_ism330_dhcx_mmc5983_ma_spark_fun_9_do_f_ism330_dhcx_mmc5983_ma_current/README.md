# Hardware/SparkFun_9DoF_ISM330DHCX-MMC5983MA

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

OOMP matched **16 of 18 eligible references (88.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 80 other references. The PCB contains 76 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R7 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ISM330DHCX | LGA-14L | No supported OOMP component family could be inferred. |
| U2 | MMC5983MA_QFN16 | LGA-16-3X3MM-4X4PINS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_9DoF-ISM330DHCX-MMC5983MA)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_ism330_dhcx_mmc5983_ma_spark_fun_9_do_f_ism330_dhcx_mmc5983_ma_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c_spi](../../navigation/board_pattern/sensor_breakout/i2c_spi/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c_spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun 9 Do F ISM330 DHCX MMC5983 MA modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ISM330DHCX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [ism330dhcx](../../navigation/functional_block/sensor/motion/ism330dhcx/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/ism330dhcx/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/sensor/motion/ism330dhcx/sparkfun/spar_4955df/README.md) | U1 ISM330DHCX (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Magnetometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [magnetic](../../navigation/functional_block/sensor/magnetic/README.md) / [mmc5983](../../navigation/functional_block/sensor/magnetic/mmc5983/README.md) / [sparkfun](../../navigation/functional_block/sensor/magnetic/mmc5983/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/sensor/magnetic/mmc5983/sparkfun/spar_4955df/README.md) | U2 MMC5983MA_QFN16 (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_4955df/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Auxiliary port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/connector/header/sparkfun/spar_4955df/README.md) | [JP3 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_4955df/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C_PU0 S_MODE (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/indicator/status/power/sparkfun/spar_f4b591/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_4955df/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_4955df_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_4955df_b7/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/chip_select/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/configuration/chip_select/sparkfun/spar_4955df/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/chip_select/sparkfun/README.md) / [spar_4955df_b9](../../navigation/functional_block/configuration/chip_select/sparkfun/spar_4955df_b9/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/configuration/strap/sparkfun/spar_f4b591/README.md) | SCX0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/configuration/strap/sparkfun/spar_4955df/README.md) | SDX0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B12 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4955df&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_4955df](../../navigation/functional_block/configuration/address/sparkfun/spar_4955df/README.md) | UNK6DOF_ADDR0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SCX0 and SDX0 may ground auxiliary pins. U2 says QFN16 on LGA lands. Verify package. The two chip selects are separate.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 86 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Motion bus | Clock, SDA/PICO and POCI/SA0 share the serial interface. The select here is for U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Auxiliary port | ISM interrupts, MAG_INT and MAG_CS share the row with SCX and SDX. |
<!-- catalogue-blocks:end -->
