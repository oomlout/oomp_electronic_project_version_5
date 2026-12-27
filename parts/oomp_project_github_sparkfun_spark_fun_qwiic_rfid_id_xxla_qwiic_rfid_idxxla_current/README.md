# Hardware/Qwiic RFID - IDXXLA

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

OOMP matched **19 of 23 eligible references (82.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J5, J6, J7 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LS1 | BUZZER-SMD | BUZZER-CCV | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | ATTINY84-ARDUINO | SO14 | No supported OOMP component family could be inferred. |
| U2 | ID-12/20SMD | ID-12_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_RFID_ID-XXLA)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_rfid_id_xxla_qwiic_rfid_idxxla_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [rfid_reader](../../navigation/board_pattern/rfid_reader/README.md) / [i2c](../../navigation/board_pattern/rfid_reader/i2c/README.md) / [sparkfun](../../navigation/board_pattern/rfid_reader/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic RFID IDXXLA modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Tag indication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [sparkfun](../../navigation/functional_block/drive/low_side_transistor/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/drive/low_side_transistor/sparkfun/spar_ad1466/README.md) | Q1 600mA/40V (unmatched) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · LS1 BUZZER-SMD (unmatched) · JP9 BUZZ (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Interrupt bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/output_pullup/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/configuration/output_pullup/sparkfun/spar_ad1466/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · JP8 INT (unmatched) |
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/configuration/address/sparkfun/spar_ad1466/README.md) | JP7 ADR (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_ad1466/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · RFID antenna 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/connector/header/sparkfun/spar_ad1466/README.md) | [J1 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_abdced](../../navigation/functional_block/connector/header/sparkfun/spar_abdced/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · RFID antenna 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ad1466_b11](../../navigation/functional_block/connector/header/sparkfun/spar_ad1466_b11/README.md) | [J6 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4c8425](../../navigation/functional_block/connector/header/sparkfun/spar_4c8425/README.md) | [J7 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_ad1466/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |
| [B7 · Rfid](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [sparkfun](../../navigation/functional_block/communication/rfid/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/communication/rfid/sparkfun/spar_ad1466/README.md) | U2 ID-12/20SMD (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_abdced](../../navigation/functional_block/indicator/status/power/sparkfun/spar_abdced/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATTINY84-ARDUINO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_ad1466/README.md) | U1 ATTINY84-ARDUINO (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_ad1466](../../navigation/functional_block/programming/isp/sparkfun/spar_ad1466/README.md) | J8 AVR_SPI_PROG_3X2TESTPOINTS (unmatched) |
| [B15 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad1466&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_27913e](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_27913e/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J6 expose the antenna pair. J8 adds MISO and reset to the shared I2C lines. J5 takes INT and J7 takes reset. DATA_UART and TAG_IN_RANGE run between reader and MCU.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B3) | I2C and supply | SCL/SCK and SDA/MOSI share programming pins. J8 adds MISO and reset. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B9) | RFID antenna 1 | ANT1 reaches the corresponding U2 reader contact. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B10) | Control and status | Use the control or status pins · Exposes ~{INT} · connects to U1 ATTINY84-ARDUINO |
| [J6](oomp_normalized/presentation/functional_blocks.html#B11) | RFID antenna 2 | ANT2 reaches the corresponding U2 reader contact. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | Control and status | Use the control or status pins · Exposes ~{RST} · connects to J8 AVR_SPI_PROG_3X2TESTPOINTS / R2 10k |
<!-- catalogue-blocks:end -->
