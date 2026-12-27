# hardware/Serial-7-Segment-Shield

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

OOMP matched **20 of 24 eligible references (83.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R14, R15 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8, R9 | 8 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R13 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ATMEGA328P-AU0 | ATMEGA328P-AU | TQFP32-08 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELDLABEL | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U$1 | 7-SEGMENT-4DIGIT-COUNTERPTH | 7-SEGMENT-4DIGIT-COUNTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_7_Segment_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_7_segment_shield_serial_7_segment_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [serial](../../navigation/board_pattern/display_shield/serial/README.md) / [sparkfun](../../navigation/board_pattern/display_shield/serial/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial 7 Segment Shield modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Programming](#programming-blocks) | [Communication](#communication-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Four digits](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/display/segment/sparkfun/spar_4bd26a/README.md) | U$1 7-SEGMENT-4DIGIT-COUNTERPTH (unmatched) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DTR reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/programming/reset/sparkfun/spar_4bd26a/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_4bd26a/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R15 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA328P-AU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_4bd26a/README.md) | ATMEGA328P-AU0 ATMEGA328P-AU (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_55b432](../../navigation/functional_block/analog/capacitor/sparkfun/spar_55b432/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_4bd26a/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_4bd26a/README.md) | [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_4bd26a_b8](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_4bd26a_b8/README.md) | [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_4bd26a_b9](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_4bd26a_b9/README.md) | [R12 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_4bd26a_b10](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_4bd26a_b10/README.md) | [R13 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/configuration/strap/sparkfun/spar_4bd26a/README.md) | JP3 NC (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_4bd26a_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_4bd26a_b12/README.md) | JP4 NC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/connector/arduino/sparkfun/spar_4bd26a/README.md) | [JP1 ARDUINO_SERIAL_PROGRAMPTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_4bd26a_b14](../../navigation/functional_block/connector/arduino/sparkfun/spar_4bd26a_b14/README.md) | U1 ARDUINO_SHIELDLABEL (unmatched) |
| [B15 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/connector/header/sparkfun/spar_4bd26a/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4bd26a&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [sparkfun](../../navigation/functional_block/connector/header/isp/sparkfun/README.md) / [spar_4bd26a](../../navigation/functional_block/connector/header/isp/sparkfun/spar_4bd26a/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 feeds the separate ATmega. JP3 and JP4 change RX and select routing. Seven segments and DP have individual resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 126 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | RX and TX reach the ATmega. JP1 adds DTR coupling to reset. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B14) | Arduino segment display | SCL and SDA reach the display board. Check JP3 and JP4 for RX and select routing. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | RX and TX reach the ATmega. JP1 adds DTR coupling to reset. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B16) | AVR programming | MOSI, MISO, SCK and RESET reach the ATmega alongside VCC and ground. |
<!-- catalogue-blocks:end -->
