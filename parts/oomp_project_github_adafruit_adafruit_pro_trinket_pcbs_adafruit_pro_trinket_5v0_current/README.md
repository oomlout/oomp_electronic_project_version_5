# Adafruit Pro Trinket 5v0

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

OOMP matched **16 of 25 eligible references (64.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| B1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1, C8 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FTDI0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_68_ohm`](https://oom.lt/electronic_resistor_0603_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | JST 2-PH | JSTPH2 | No supported OOMP component family could be inferred. |
| CN1 | USBMICRO_20329 | 4UCONN_20329 | Component family was inferred, but package size was not. |
| D1 | 3.6v | SOD-323 | Component family was inferred, but package size was not. |
| D2 | SCHOTTKY | SOD-123FL | Component family was inferred, but package size was not. |
| D4 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| IC1 | ATmega328P | MLF32-TH | No supported OOMP component family could be inferred. |
| IC2 | MIC5225-5v | SOT23-5L | No supported OOMP component family could be inferred. |
| Q1 | reset | BTN_KMR2_4.6X2.8 | Component family was inferred, but package size was not. |
| Y1 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Pro-Trinket-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pro_trinket_pcbs_adafruit_pro_trinket_5v0_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pro Trinket 5v0 modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/programming/reset/adafruit/adaf_31f146/README.md) | Q1 reset (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [adafruit](../../navigation/functional_block/communication/usb_filter/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/communication/usb_filter/adafruit/adaf_31f146/README.md) | CN1 USBMICRO_20329 (unmatched) · [R1 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R2 68 (0603)](https://oom.lt/electronic_resistor_0603_68_ohm) · [R3 1.5K (0603)](https://oom.lt/electronic_resistor_0603_1500_ohm) · [D1 3.6v](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [D4 3.6V](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/indicator/status/power/adafruit/adaf_31f146/README.md) | [PWR0 green](https://oom.lt/electronic_led_0805_green) · [R4 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_80430a](../../navigation/functional_block/indicator/activity/adafruit/adaf_80430a/README.md) | [B1 red](https://oom.lt/electronic_led_0805_red) · [R5 470 (0603)](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATmega328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega328/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/controller/microcontroller/atmega328/adafruit/adaf_31f146/README.md) | IC1 ATmega328P (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · MIC5225-5v](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic52255](../../navigation/functional_block/power_supply/linear_regulator/mic52255/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic52255/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/power_supply/linear_regulator/mic52255/adafruit/adaf_31f146/README.md) | IC2 MIC5225-5v (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_80430a](../../navigation/functional_block/analog/capacitor/adafruit/adaf_80430a/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [adafruit](../../navigation/functional_block/analog/diode/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/analog/diode/adafruit/adaf_31f146/README.md) | [D2 SCHOTTKY](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/clock/resonator/adafruit/adaf_31f146/README.md) | Y1 16MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/connector/battery/adafruit/adaf_31f146/README.md) | BAT0 JST 2-PH (unmatched) |
| [B11 · Analog channels A6 and A7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80430a](../../navigation/functional_block/connector/header/adafruit/adaf_80430a/README.md) | [JP2 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B12 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_31f146](../../navigation/functional_block/connector/header/adafruit/adaf_31f146/README.md) | [JP1 PINHD-1X12-CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B13 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_80430a_b13](../../navigation/functional_block/connector/header/adafruit/adaf_80430a_b13/README.md) | [JP4 PINHD-1X12-CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B14 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31f146&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [adafruit](../../navigation/functional_block/connector/uart/adafruit/README.md) / [adaf_80430a](../../navigation/functional_block/connector/uart/adafruit/adaf_80430a/README.md) | [FTDI0 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 adds A6 and A7. FTDI0 exposes UART with DTR/RTS reset coupling. USB D- and D+ reach D7 and D2. 16 MHz Y1, two data clamps and a VBUS diode to +5V.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Analog channels A6 and A7 | Connect analog inputs to the two extra ADC channels on the ATmega328P. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes +5V, D3, D4, D5, D6, D8, GND and more · connects to IC1 ATmega328P / Q1 reset |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Digital I/O | Connect external digital inputs or outputs · Exposes A0, A1, A2, A3, A4, A5, AREF and more · connects to IC1 ATmega328P |
| [FTDI0](oomp_normalized/presentation/functional_blocks.html#B14) | UART serial | Connect serial transmit and receive lines · Exposes DTR/RTS, GND, RXD, TXD, VBUS · connects to IC1 ATmega328P / C3 0.1uF |
<!-- catalogue-blocks:end -->
