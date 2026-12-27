# Hardware/OpenSegment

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

OOMP matched **35 of 44 eligible references (79.5%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5, JP6 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9, JP10, JP12, JP13 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8 | 8 | [`electronic_transistor_sot_23_bipolar_pnp`](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8, R9 | 8 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | FTDI_BASIC | FTDI_BASIC | No supported OOMP component family could be inferred. |
| JP11 | Serial | JST-3-PTH | No supported OOMP component family could be inferred. |
| Q9 | MMBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| Q10 | MMBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| Q11 | MMBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| Q12 | MMBT2222 | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | MIC5219 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 7-SEGMENT-4DIGIT-COUNTERPTH | 7-SEGMENT-4DIGIT-COUNTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/OpenSegment)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_open_segment_open_segment_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_controller](../../navigation/board_pattern/display_controller/README.md) / [seven_segment](../../navigation/board_pattern/display_controller/seven_segment/README.md) / [sparkfun](../../navigation/board_pattern/display_controller/seven_segment/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Open Segment modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Display](#display-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/programming/reset/sparkfun/spar_e4f940/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Four-digit display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [seven_segment](../../navigation/functional_block/display/seven_segment/README.md) / [sparkfun](../../navigation/functional_block/display/seven_segment/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/display/seven_segment/sparkfun/spar_e4f940/README.md) | U3 7-SEGMENT-4DIGIT-COUNTERPTH (unmatched) · [Q1 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R2 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q2 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R3 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q3 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R4 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q4 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R5 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q5 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R6 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q6 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R7 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q7 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R8 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · [Q8 PNP](https://oom.lt/electronic_transistor_sot_23_bipolar_pnp) · [R9 33/68](https://oom.lt/electronic_resistor_0402_33_ohm) · Q9 MMBT2222 (unmatched) · Q10 MMBT2222 (unmatched) · Q11 MMBT2222 (unmatched) · Q12 MMBT2222 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/indicator/status/power/sparkfun/spar_e4f940/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_e4f940/README.md) | U2 ATMEGA328 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5219](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_e4f940/README.md) | U1 MIC5219 (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e4f940/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9d5c3b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9d5c3b/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/analog/capacitor/sparkfun/spar_e4f940/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B7 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_e4f940/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/configuration/strap/sparkfun/spar_e4f940/README.md) | SJ1 Counter Ctl (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_e4f940_b9](../../navigation/functional_block/configuration/strap/sparkfun/spar_e4f940_b9/README.md) | SJ2 Counter Ctl (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/connector/contact/sparkfun/spar_e4f940/README.md) | JP11 Serial (unmatched) |
| [B11 · I2C, SPI and UART](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940/README.md) | [JP2 Connections](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B12 · A7 analog access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940_b12](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940_b12/README.md) | [JP10 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940_b13](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940_b13/README.md) | [JP12 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940_b14](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940_b14/README.md) | [JP13 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · A6 analog access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940_b15](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940_b15/README.md) | [JP9 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4f940_b16](../../navigation/functional_block/connector/header/sparkfun/spar_e4f940_b16/README.md) | [JP8 RESET](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4f940&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_e4f940](../../navigation/functional_block/connector/uart/sparkfun/spar_e4f940/README.md) | JP1 FTDI_BASIC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes UART, I2C and SPI. JP1 includes the capacitive reset input, JP8 takes RST directly and JP13 repeats I2C. SJ1 and SJ2 ground COUNTER and ANALOG independently.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 151 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | I2C, SPI and UART | Access SDA/SCL, SCK/SDI/SDO and RXI/TXO alongside RAW, ground and slave select. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B12) | A7 analog access | A7 reaches the corresponding AVR analog channel. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B13) | Power rails | Exposes GND, RAW |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B14) | I²C access | Connect a controller to the clock and data pair · Exposes SCL, SDA · connects to U2 ATMEGA328 |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B15) | A6 analog access | A6 reaches the corresponding AVR analog channel. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | Control and status | Use the control or status pins · Exposes RST · connects to C3 0.1uF / R1 10k |
<!-- catalogue-blocks:end -->
