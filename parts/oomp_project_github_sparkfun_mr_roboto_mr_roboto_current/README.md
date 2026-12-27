# Hardware/MrRoboto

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

OOMP matched **12 of 29 eligible references (41.4%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 68uF | EIA3528 | Component family was inferred, but package size was not. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| IC1 | NCP1402 | SOT23-5 | No supported OOMP component family could be inferred. |
| JP3 | JST-PTH | JST-2-PTH-KIT | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| LED2 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED3 | RED | LED5MM-KIT | Component family was inferred, but package size was not. |
| Q1 | TRANSISTOR_NPNSOT23 | SOT23 | Component family was inferred, but package size was not. |
| R1 | 1k | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R3 | 1k | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R4 | TRIMPOT-2 | TRIMPOT_TC33 | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | PHOTOCELLPTH | PHOTOCELL-KIT | Component family was inferred, but package size was not. |
| SG1 | BUZZER | BUZZER-12MM-NS-KIT | No supported OOMP component family could be inferred. |
| U1 | ATmega328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | LCD-8x2 | LCD-8X2-KIT | No supported OOMP component family could be inferred. |
| U4 | TMP36TO-92-KIT | TO-92-KIT | No supported OOMP component family could be inferred. |
| Y1 | 16mhz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mr.Roboto)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_controller](../../navigation/board_pattern/display_controller/README.md) / [lcd](../../navigation/board_pattern/display_controller/lcd/README.md) / [sparkfun](../../navigation/board_pattern/display_controller/lcd/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Mr Roboto modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Drive](#drive-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Input boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1402](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/sparkfun/spar_bda88a/README.md) | IC1 NCP1402 (unmatched) · L1 47uH (unmatched) · D1 MBRA140 (unmatched) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_bda88a/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_bda88a_b18](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_bda88a_b18/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_bda88a_b19](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_bda88a_b19/README.md) | C5 68uF (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/programming/reset/sparkfun/spar_bda88a/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LED and links](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/indicator/activity/sparkfun/spar_bda88a/README.md) | LED2 RED (unmatched) · R1 1k (unmatched) · JP6 JUMPER-2SMD-NO-NS (unmatched) · JP7 JUMPER-2SMD-NO-NS (unmatched) |
| [B4 · LED and links](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_bda88a_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_bda88a_b4/README.md) | LED3 RED (unmatched) · R3 1k (unmatched) · JP8 JUMPER-2SMD-NO-NS (unmatched) · JP10 JUMPER-2SMD-NO-NS (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATmega328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_bda88a/README.md) | U1 ATmega328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · LCD-8x2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [sparkfun](../../navigation/functional_block/display/panel/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/display/panel/sparkfun/spar_bda88a/README.md) | U3 LCD-8x2 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · TRANSISTOR_NPNSOT23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [sparkfun](../../navigation/functional_block/drive/backlight/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/drive/backlight/sparkfun/spar_bda88a/README.md) | Q1 TRANSISTOR_NPNSOT23 (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · TMP36TO-92-KIT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [tmp36](../../navigation/functional_block/sensor/environmental/tmp36/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/spar_bda88a/README.md) | U4 TMP36TO-92-KIT (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_bda88a/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_bda88a_b10](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_bda88a_b10/README.md) | R5 PHOTOCELLPTH (unmatched) |
| [B11 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_bda88a/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/audio/buzzer/sparkfun/spar_bda88a/README.md) | SG1 BUZZER (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/clock/resonator/sparkfun/spar_bda88a/README.md) | Y1 16mhz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/connector/contact/sparkfun/spar_bda88a/README.md) | JP3 JST-PTH (unmatched) |
| [B15 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/connector/uart/sparkfun/spar_bda88a/README.md) | [JP9 Program](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/potentiometer/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/input/potentiometer/sparkfun/spar_bda88a/README.md) | R4 TRIMPOT-2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bda88a&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_bda88a](../../navigation/functional_block/test/contact/sparkfun/spar_bda88a/README.md) | TP1 TP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP9 takes serial and DTR reset. SPI pins serve the LCD alongside D4, D7 and D8. R4 controls contrast. A1 reaches TMP36 while A0 senses the divider. U1 pads 19 and 22 are singletons. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 114 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm IC1 NCP1402 value against NCP1400 library device before reuse.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RX-I, TX-O, VCC · connects to U1 ATmega328 / C2 0.1uF |
<!-- catalogue-blocks:end -->
