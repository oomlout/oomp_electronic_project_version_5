# Hardware/Qwiic/SparkFun_6DoF_LSM6DSV16X

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_6_do_f_lsm6_dsv16_x_spark_fun_6_do_f_lsm6_dsv16_x_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 90 other references. The PCB contains 87 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8 | 2 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 110pF | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 110pF | 0603 | The exact normalized component is not present in the OOMP parts directory. |
| P1 | 110pF | 0603 | No supported OOMP component family could be inferred. |
| P2 | 110pF | 0603 | No supported OOMP component family could be inferred. |
| U1 | LSM6DSV16X | LGA-14L | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_6DoF_LSM6DSV16X)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_6_do_f_lsm6_dsv16_x_spark_fun_6_do_f_lsm6_dsv16_x_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun 6 Do F LSM6 DSV16 X modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_be9a0e/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B19 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/connector/header/sparkfun/spar_be9a0e/README.md) | [JP3 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_be9a0e/README.md) | [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C_PU0 S_MODE (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_6d421f](../../navigation/functional_block/indicator/status/power/sparkfun/spar_6d421f/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LSM6DSV16X](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm6dsv16x](../../navigation/functional_block/sensor/motion/lsm6dsv16x/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/lsm6dsv16x/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/sensor/motion/lsm6dsv16x/sparkfun/spar_be9a0e/README.md) | U1 LSM6DSV16X (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/analog/capacitor/sparkfun/spar_be9a0e/README.md) | [C5 110pF](https://oom.lt/electronic_capacitor_0603_110_pico_farad) (candidate) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_be9a0e_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_be9a0e_b6/README.md) | [C6 110pF](https://oom.lt/electronic_capacitor_0603_110_pico_farad) (candidate) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_be9a0e_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_be9a0e_b7/README.md) | P1 110pF (unmatched) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_be9a0e_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_be9a0e_b8/README.md) | P2 110pF (unmatched) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_f4b591/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/analog/resistor/sparkfun/spar_be9a0e/README.md) | [R7 0](https://oom.lt/electronic_resistor_0603_0_ohm) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_be9a0e_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_be9a0e_b13/README.md) | [R8 0](https://oom.lt/electronic_resistor_0603_0_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_be9a0e/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [sparkfun](../../navigation/functional_block/configuration/address_bias/sparkfun/README.md) / [spar_be9a0e_b11](../../navigation/functional_block/configuration/address_bias/sparkfun/spar_be9a0e_b11/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/configuration/strap/sparkfun/spar_be9a0e/README.md) | SCX0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_be9a0e_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_be9a0e_b15/README.md) | SDX0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B16 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_be9a0e](../../navigation/functional_block/configuration/address/sparkfun/spar_be9a0e/README.md) | ADDR0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B17 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_be9a0e_b17](../../navigation/functional_block/configuration/strap/sparkfun/spar_be9a0e_b17/README.md) | PAD1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B18 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_be9a0e_b18](../../navigation/functional_block/configuration/strap/sparkfun/spar_be9a0e_b18/README.md) | PAD2 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=be9a0e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
