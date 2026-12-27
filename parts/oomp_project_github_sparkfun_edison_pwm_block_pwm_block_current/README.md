# Hardware/PWM_Block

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

OOMP matched **29 of 34 eligible references (85.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 | 14 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| U1 | PCA9685 | TSSOP-28_4MM | No supported OOMP component family could be inferred. |
| U2 | PCA9306 | PCA9306DC-1_1 | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U4 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_PWM_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_pwm_block_pwm_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [i2c](../../navigation/board_pattern/driver/i2c/README.md) / [sparkfun](../../navigation/board_pattern/driver/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="PWM Block modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · PCA9306 bus bridge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/README.md) / [spar_0fade8](../../navigation/functional_block/level_translation/integrated/pca9306/sparkfun/spar_0fade8/README.md) | U2 PCA9306 (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · R4 DNP (unmatched) · R5 DNP (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · PCA9685 control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [pwm](../../navigation/functional_block/controller/pwm/README.md) / [pca9685](../../navigation/functional_block/controller/pwm/pca9685/README.md) / [sparkfun](../../navigation/functional_block/controller/pwm/pca9685/sparkfun/README.md) / [spar_0fade8](../../navigation/functional_block/controller/pwm/pca9685/sparkfun/spar_0fade8/README.md) | U1 PCA9685 (unmatched) · SJ1 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ2 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ3 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ4 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ5 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ6 JUMPER-PAD-2-NOYES_SILK (unmatched) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R16 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R17 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R18 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R19 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_89d6be/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_89d6be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_89d6be/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_0fade8](../../navigation/functional_block/analog/diode/sparkfun/spar_0fade8/README.md) | D1 B340A (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0fade8](../../navigation/functional_block/configuration/strap/sparkfun/spar_0fade8/README.md) | SJ7 VIN_ENABLE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Channel supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a6fd92](../../navigation/functional_block/connector/header/sparkfun/spar_a6fd92/README.md) | [JP9 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · PWM 0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B9 · PWM 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b9](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b9/README.md) | [JP2 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · PWM 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b10](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b10/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B11 · PWM 3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b11](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b11/README.md) | [JP4 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B12 · PWM 4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b12](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b12/README.md) | [JP5 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B13 · PWM 5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b13](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b13/README.md) | [JP6 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B14 · PWM 6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b14](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b14/README.md) | [JP7 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B15 · PWM 7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fade8_b15](../../navigation/functional_block/connector/header/sparkfun/spar_0fade8_b15/README.md) | [JP8 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U4 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B17 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fade8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | U3 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

PCA9685 runs on VSYS. Channels 0-7 have VCC pulls and headers. CH8-15 stay open. SJ7 offers a diode path from VSYS. R4/R5 marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 254 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B7) | Channel supply | VCC and ground feed the eight output rows. Check D1 and SJ7 before external supply use. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | PWM 0 | Access U1 CH0 with R13 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | PWM 1 | Access U1 CH1 with R12 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | PWM 2 | Access U1 CH2 with R11 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | PWM 3 | Access U1 CH3 with R10 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | PWM 4 | Access U1 CH4 with R9 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | PWM 5 | Access U1 CH5 with R8 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B14) | PWM 6 | Access U1 CH6 with R7 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | PWM 7 | Access U1 CH7 with R6 to VCC, plus VCC and ground. Check the SJ7 supply path. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B16) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 reach U2. |
<!-- catalogue-blocks:end -->
