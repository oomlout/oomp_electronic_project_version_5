# projects/Bare Bones Arduino/Bare Bones Arduino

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

OOMP matched **2 of 14 eligible references (14.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CAPPTH | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| C2 | CAPPTH | CAP-PTH-SMALL | Component family was inferred, but package size was not. |
| J1 | POWER_JACKPTH | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| J2 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| LED2 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| LED3 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| R1 | RESISTORPTH-1/4W | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | RESISTORPTH-1/4W | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | RESISTORPTH-1/4W | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | RESISTORPTH-1/4W | AXIAL-0.4 | Component family was inferred, but package size was not. |
| U1 | ATMEGA328P_PDIP | DIL28-3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Eagle_Class_Tools)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_eagle_class_tools_bare_bones_arduino_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Bare Bones Arduino modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/programming/reset/sparkfun/spar_753580/README.md) | R1 RESISTORPTH-1/4W (unmatched) · C2 CAPPTH (unmatched) |
| [B9 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/programming/debug_port/sparkfun/spar_753580/README.md) | J2 AVR_SPI_PRG_6PTH (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/indicator/activity/sparkfun/spar_753580/README.md) | LED1 LED5MM (unmatched) · R2 RESISTORPTH-1/4W (unmatched) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_753580_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_753580_b3/README.md) | LED2 LED5MM (unmatched) · R3 RESISTORPTH-1/4W (unmatched) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_753580_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_753580_b4/README.md) | LED3 LED5MM (unmatched) · R4 RESISTORPTH-1/4W (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P_PDIP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_753580/README.md) | U1 ATMEGA328P_PDIP (unmatched) · C1 CAPPTH (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Analog signals + Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/connector/header/sparkfun/spar_753580/README.md) | [JP1 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B7 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/connector/power/sparkfun/spar_753580/README.md) | J1 POWER_JACKPTH (unmatched) |
| [B8 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=753580&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_753580](../../navigation/functional_block/connector/uart/sparkfun/spar_753580/README.md) | [JP2 ARDUINO_SERIAL_PROGRAMPTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 exposes PC0 to PC5 and both rails. JP2 couples DTR to reset and crosses TXO to RX. J2 provides SPI programming. Both XTAL pins are unassigned.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Analog signals + Digital I/O | Exposes GND, VCC · connects to U1 ATMEGA328P_PDIP |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes CTS, DTR, GND, RX, TX, VCC · connects to U1 ATMEGA328P_PDIP / C2 CAPPTH |
<!-- catalogue-blocks:end -->
