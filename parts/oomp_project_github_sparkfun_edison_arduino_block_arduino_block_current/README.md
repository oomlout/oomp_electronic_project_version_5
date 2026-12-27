# Hardware/arduino_block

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

OOMP matched **18 of 25 eligible references (72.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C10 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R11 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S1 | RESET | TACTILE_SWITCH-SMD-RIGHT-ANGLE | No supported OOMP component family could be inferred. |
| U1 | MIC5205-3.3V (150mA) | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |
| U4 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U5 | TXB0104PWRSOIC14 | SO14 | No supported OOMP component family could be inferred. |
| Y1 | 8MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_Arduino_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="arduino block modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Level translation](#level-translation-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_0020e4/README.md) | U4 ATMEGA328 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Serial selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/spar_0020e4/README.md) | U5 TXB0104PWRSOIC14 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · SJ1 TX (unmatched) · SJ2 RX (unmatched) · SJ3 TX (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset and DTR](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/programming/reset/sparkfun/spar_0020e4/README.md) | S1 RESET (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/indicator/activity/sparkfun/spar_0020e4/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/indicator/status/power/sparkfun/spar_0020e4/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · MIC5205-3.3V (150mA)](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic520533](../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic520533/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/power_supply/linear_regulator/mic520533/sparkfun/spar_0020e4/README.md) | U1 MIC5205-3.3V (150mA) (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/clock/resonator/sparkfun/spar_0020e4/README.md) | Y1 8MHZ (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/configuration/strap/sparkfun/spar_0020e4/README.md) | SJ5 DCIN (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_0020e4_b9](../../navigation/functional_block/configuration/strap/sparkfun/spar_0020e4_b9/README.md) | SJ4 VIN (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · FTDI programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0020e4](../../navigation/functional_block/connector/header/sparkfun/spar_0020e4/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B11 · ADC pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0020e4_b11](../../navigation/functional_block/connector/header/sparkfun/spar_0020e4_b11/README.md) | [JP4 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · ADC pair](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_605436](../../navigation/functional_block/connector/header/sparkfun/spar_605436/README.md) | [JP5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Analog and SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0020e4_b13](../../navigation/functional_block/connector/header/sparkfun/spar_0020e4_b13/README.md) | [JP2 M12NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · Serial and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0020e4_b14](../../navigation/functional_block/connector/header/sparkfun/spar_0020e4_b14/README.md) | [JP3 M12NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B15 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B16 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 uses explicit ATMEGA328 value on ATMEGA168 symbol. Y1 is an 8 MHz resonator. SJ1-3 choose UART and DTR sources for TXB0104. No speed suffix supplied.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 259 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | FTDI programming | Serial TX and RX cross to U4. DTR reaches RESET via C2. VCC and ground included. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | ADC pair | U4 analog channels A4 and A5 connect here. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | ADC pair | U4 analog channels A6 and A7 connect here. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Analog and SPI | U4 A0-3, D10 and MISO/MOSI/SCK accompany reset, VIN, VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Serial and GPIO | U4 D2-9 and ARD_RX/TX with reset and ground. U5 shares the UART. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B15) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. UART and reset options reach U5. |
<!-- catalogue-blocks:end -->
