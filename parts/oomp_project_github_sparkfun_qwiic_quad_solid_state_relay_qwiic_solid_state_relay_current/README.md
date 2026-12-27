# Hardware/Qwiic Solid State Relay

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

OOMP matched **34 of 43 eligible references (79.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 58 other references. The PCB contains 79 footprints. Assembly placement coverage is unavailable. The match total includes 8 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D11 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R6, R7, R9, R10, R11, R13 | 9 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R8, R12 | 4 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15, R17 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| K1 | Solid State Relay - 40A | SSR-40DA-H | No supported OOMP component family could be inferred. |
| K2 | Solid State Relay - 40A | SSR-40DA-H | No supported OOMP component family could be inferred. |
| K3 | Solid State Relay - 40A | SSR-40DA-H | No supported OOMP component family could be inferred. |
| K4 | Solid State Relay - 40A | SSR-40DA-H | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U4 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Quad_Solid_State_Relay)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [relay_controller](../../navigation/board_pattern/relay_controller/README.md) / [i2c](../../navigation/board_pattern/relay_controller/i2c/README.md) / [sparkfun](../../navigation/board_pattern/relay_controller/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Solid State Relay modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Relay control 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [sparkfun](../../navigation/functional_block/drive/relay/sparkfun/README.md) / [spar_f5e937](../../navigation/functional_block/drive/relay/sparkfun/spar_f5e937/README.md) | K2 Solid State Relay - 40A (unmatched) · Q1 600mA/40V (unmatched) · [R2 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Relay control 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [sparkfun](../../navigation/functional_block/drive/relay/sparkfun/README.md) / [spar_f5e937_b2](../../navigation/functional_block/drive/relay/sparkfun/spar_f5e937_b2/README.md) | K1 Solid State Relay - 40A (unmatched) · Q2 600mA/40V (unmatched) · [R5 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Relay control 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [sparkfun](../../navigation/functional_block/drive/relay/sparkfun/README.md) / [spar_f5e937_b3](../../navigation/functional_block/drive/relay/sparkfun/spar_f5e937_b3/README.md) | K3 Solid State Relay - 40A (unmatched) · Q3 600mA/40V (unmatched) · [R8 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Relay control 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [relay](../../navigation/functional_block/drive/relay/README.md) / [sparkfun](../../navigation/functional_block/drive/relay/sparkfun/README.md) / [spar_f5e937_b4](../../navigation/functional_block/drive/relay/sparkfun/spar_f5e937_b4/README.md) | K4 Solid State Relay - 40A (unmatched) · Q4 600mA/40V (unmatched) · [R12 47](https://oom.lt/electronic_resistor_0603_47_ohm) · [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_161b11/README.md) | [J2 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B14 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/connector/header/sparkfun/spar_161b11/README.md) | [J4 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_161b11/README.md) | [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R15 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f5e937](../../navigation/functional_block/indicator/activity/sparkfun/spar_f5e937/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f5e937_b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_f5e937_b8/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f5e937_b9](../../navigation/functional_block/indicator/activity/sparkfun/spar_f5e937_b9/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_f5e937_b10](../../navigation/functional_block/indicator/activity/sparkfun/spar_f5e937_b10/README.md) | [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/indicator/status/power/sparkfun/spar_161b11/README.md) | [D11 RED](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · ATTINY84-ARDUINO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_f5e937](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_f5e937/README.md) | U4 ATTINY84-ARDUINO (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/configuration/address/sparkfun/spar_161b11/README.md) | ADR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/programming/isp/sparkfun/spar_161b11/README.md) | J9 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |
| [B17 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5e937&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_161b11](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_161b11/README.md) | [R17 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 to J3 expose I2C. J9 adds MISO and reset for ISP. J4 repeats reset. Q1 drives K2 and Q2 drives K1. K3 and K4 follow numbering. Only control terminals are represented.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | I2C and supply | SCL/SCK and SDA/MOSI share programming pins. J9 adds MISO and reset. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | Control and status | Use the control or status pins · Exposes ~{RESET} · connects to J9 AVR_SPI_PROG_3X2TESTPOINTS / R17 4.7k |
<!-- catalogue-blocks:end -->
