# hardware/Serial-7-Segment-Display

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial7_segment_display_serial_7_segment_display_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **22 of 24 eligible references (91.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 30 footprints. The last render placed 18 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP3, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP2, JP6, JP7, JP8 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R6, R7, R8, R9, R10 | 8 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ATMEGA328P-AU0 | ATMEGA328P-AU | TQFP32-08 | No supported OOMP component family could be inferred. |
| LED1 | 7-SEGMENT-4DIGIT-YOUNGSUN | 7-SEGMENT-4DIGIT-YOUNGSUN | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial7SegmentDisplay)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial7_segment_display_serial_7_segment_display_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [serial](../../navigation/board_pattern/display_breakout/serial/README.md) / [sparkfun](../../navigation/board_pattern/display_breakout/serial/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial 7 Segment Display modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Programming](#programming-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Segment](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/display/segment/sparkfun/spar_b2ff23/README.md) | LED1 7-SEGMENT-4DIGIT-YOUNGSUN (unmatched) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R6 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R10 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/programming/reset/sparkfun/spar_b2ff23/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATMEGA328P-AU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_b2ff23/README.md) | ATMEGA328P-AU0 ATMEGA328P-AU (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/analog/capacitor/sparkfun/spar_b2ff23/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23/README.md) | [JP2 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23_b6](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23_b6/README.md) | [JP6 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23/README.md) | [JP7 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23_b6](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23_b6/README.md) | [JP8 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b2ff23_b9](../../navigation/functional_block/connector/header/sparkfun/spar_b2ff23_b9/README.md) | [JP12 M10SIP_NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2ff23&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_b2ff23](../../navigation/functional_block/connector/uart/sparkfun/spar_b2ff23/README.md) | [JP11 M05PTH-NS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 and JP7 repeat SDA and SCL. JP11 couples reset via C3 beside UART. JP12 provides SPI, reset and ADC6/7. R2 and R8 also serve colon and apostrophe cathodes.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 95 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes GND, VCC |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B7) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to ATMEGA328P-AU0 ATMEGA328P-AU |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B8) | Power rails | Exposes GND, VCC |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B9) | SPI access | Access the synchronous serial bus · Exposes ADC6, ADC7, GND, MISO, MOSI, RESET, RX and more · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes GND, RX, TX, VCC · connects to ATMEGA328P-AU0 ATMEGA328P-AU / C3 0.1uF |
<!-- catalogue-blocks:end -->
