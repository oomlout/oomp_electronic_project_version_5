# Hardware/Qwiic_Power_Meter-ACS37800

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

OOMP matched **21 of 22 eligible references (95.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 64 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| HI0, J3, J5, LO0 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9 | 4 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RSENSE0 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ACS37800 | ACS37800_THROUGH_HOLE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfunX/Qwiic_Power_Meter-ACS37800)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_meter](../../navigation/board_pattern/power_meter/README.md) / [i2c](../../navigation/board_pattern/power_meter/i2c/README.md) / [sparkfun_x](../../navigation/board_pattern/power_meter/i2c/sparkfun_x/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Power Meter - ACS37800 (Qwiic) modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Line sensing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [voltage_divider](../../navigation/functional_block/analog/voltage_divider/README.md) / [sparkfun_x](../../navigation/functional_block/analog/voltage_divider/sparkfun_x/README.md) / [spar_a706c6](../../navigation/functional_block/analog/voltage_divider/sparkfun_x/spar_a706c6/README.md) | [RSENSE0 8.2k](https://oom.lt/electronic_resistor_0603_8200_ohm) · [R6 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R7 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R8 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R9 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun_x](../../navigation/functional_block/analog/rail_bias/sparkfun_x/README.md) / [spar_a706c6](../../navigation/functional_block/analog/rail_bias/sparkfun_x/spar_a706c6/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun_x](../../navigation/functional_block/analog/rail_bias/sparkfun_x/README.md) / [spar_a706c6_b7](../../navigation/functional_block/analog/rail_bias/sparkfun_x/spar_a706c6_b7/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_b68908](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_b68908/README.md) | [J2 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · High sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun_x](../../navigation/functional_block/connector/header/sparkfun_x/README.md) / [spar_a706c6](../../navigation/functional_block/connector/header/sparkfun_x/spar_a706c6/README.md) | [HI0 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Meter I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun_x](../../navigation/functional_block/connector/header/sparkfun_x/README.md) / [spar_a706c6_b11](../../navigation/functional_block/connector/header/sparkfun_x/spar_a706c6_b11/README.md) | [J3 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Meter I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun_x](../../navigation/functional_block/connector/header/sparkfun_x/README.md) / [spar_a706c6_b12](../../navigation/functional_block/connector/header/sparkfun_x/spar_a706c6_b12/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Low sense](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun_x](../../navigation/functional_block/connector/header/sparkfun_x/README.md) / [spar_a706c6_b13](../../navigation/functional_block/connector/header/sparkfun_x/spar_a706c6_b13/README.md) | [LO0 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_14f250](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_14f250/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_f4b591](../../navigation/functional_block/indicator/status/power/sparkfun/spar_f4b591/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ACS37800](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs37800](../../navigation/functional_block/sensor/current/acs37800/README.md) / [sparkfun_x](../../navigation/functional_block/sensor/current/acs37800/sparkfun_x/README.md) / [spar_a706c6](../../navigation/functional_block/sensor/current/acs37800/sparkfun_x/spar_a706c6/README.md) | U1 ACS37800 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/strap/sparkfun_x/README.md) / [spar_a706c6](../../navigation/functional_block/configuration/strap/sparkfun_x/spar_a706c6/README.md) | IP+0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun_x](../../navigation/functional_block/configuration/strap/sparkfun_x/README.md) / [spar_a706c6_b9](../../navigation/functional_block/configuration/strap/sparkfun_x/spar_a706c6_b9/README.md) | VINN0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 has banks of IP+ and IP− pads. HI can link to IP+. R6–R9 scale HI and LO across RSENSE0. Check VINN0 separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 141 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | Meter I²C | SDA and SCL share U1 and both Qwiic ports. Check I2C0 for pull-up bias. |
| [HI0](oomp_normalized/presentation/functional_blocks.html#B10) | High sense | HI feeds R6 and the optional IP+0 link. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | Meter I/O | U1 DIO line with a 4.7k pull-down on IO0 or IO1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B12) | Meter I/O | U1 DIO line with a 4.7k pull-down on IO0 or IO1. |
| [LO0](oomp_normalized/presentation/functional_blocks.html#B13) | Low sense | R8 and R9 lead to VINN. Check VINN0 before assuming a return. |
<!-- catalogue-blocks:end -->
