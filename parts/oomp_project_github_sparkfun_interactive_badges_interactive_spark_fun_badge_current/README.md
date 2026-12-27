# Hardware/Interactive_SparkFun_Badge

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

OOMP matched **13 of 24 eligible references (54.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 20mm coincell | BATTCON_20MM_4LEGS | No supported OOMP component family could be inferred. |
| D3 | DIODE-ZENER3.3V | SOD-323 | Component family was inferred, but package size was not. |
| D4 | DIODE-ZENER3.3V | SOD-323 | Component family was inferred, but package size was not. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| SG1 | BUZZERSMD2 | BUZZER-CCV | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U$1 | LED-TRICOLOR-NO-COMPLCC-6-SMD | PLCC-6-LED | Component family was inferred, but package size was not. |
| U$3 | ALPHABET | INITIALS | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Interactive_Badges)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_interactive_badges_interactive_spark_fun_badge_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [badge](../../navigation/board_pattern/wearable/badge/README.md) / [sparkfun](../../navigation/board_pattern/wearable/badge/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Interactive Spark Fun Badge modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Programming](#programming-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RGB lamp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_6b1106/README.md) | U$1 LED-TRICOLOR-NO-COMPLCC-6-SMD (unmatched) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b1106/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/indicator/status/power/sparkfun/spar_6b1106/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/programming/reset/sparkfun/spar_6b1106/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/programming/isp/sparkfun/spar_6b1106/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_6b1106/README.md) | U1 ATMEGA328P (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/analog/diode/sparkfun/spar_6b1106/README.md) | [D3 DIODE-ZENER3.3V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B7 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_6b1106_b7](../../navigation/functional_block/analog/diode/sparkfun/spar_6b1106_b7/README.md) | [D4 DIODE-ZENER3.3V](https://oom.lt/electronic_diode_zener_sod_323) (candidate) |
| [B8 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_6b1106/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/audio/buzzer/sparkfun/spar_6b1106/README.md) | SG1 BUZZERSMD2 (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_6b1106/README.md) | BAT1 20mm coincell (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/connector/header/sparkfun/spar_6b1106/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6b1106_b12](../../navigation/functional_block/connector/header/sparkfun/spar_6b1106_b12/README.md) | [JP2 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B13 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/connector/uart/sparkfun/spar_6b1106/README.md) | JP1 FTDI_BASICPTH (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [contact_array](../../navigation/functional_block/input/contact_array/README.md) / [sparkfun](../../navigation/functional_block/input/contact_array/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/input/contact_array/sparkfun/spar_6b1106/README.md) | U$3 ALPHABET (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_6b1106](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_6b1106/README.md) | S2 SWITCH-SPDTSMD (unmatched) |
| [B16 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b1106&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_6b1106_b16](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_6b1106_b16/README.md) | S1 TAC_SWITCHSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 brings out UART with DTR reset. JP2 exposes I2C and analog signals, JP3 has D3 to D8 and J1 has ISP. ALPHABET shares MOSI and the three LED channels. S1 parallels the supply switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | Connect external digital inputs or outputs · Exposes D3, D4, D5, D6, D7, D8 · connects to U1 ATMEGA328P |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | I²C access | Connect a controller to the clock and data pair · Exposes A0, A1, A2, A3, A6, A7, SCL and more · connects to U1 ATMEGA328P |
<!-- catalogue-blocks:end -->
