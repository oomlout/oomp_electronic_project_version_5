# ArduSensor Shield/Hardware/ArduSensor Shield-v11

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6, JP7, JP8, JP15 | 5 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12, JP13 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP14 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED_BARGRAPH_10 | LED_BARGAPH_10 | Component family was inferred, but package size was not. |
| R1 | 330 | 1_6W-RES | Component family was inferred, but package size was not. |
| R2 | 330 | 1_6W-RES | Component family was inferred, but package size was not. |
| R3 | 330 | 1_6W-RES | Component family was inferred, but package size was not. |
| R4 | 330 | RPACK-SIP-PTH-5 | PCB pad count or mounting type conflicts with the inferred part. |
| R5 | 330 | RPACK-SIP-PTH-5 | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | SWITCH-MOMENTARY-2PTH | TACTILE-PTH | No supported OOMP component family could be inferred. |
| SG1 | BUZZERPTH | BUZZER-12MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qtechknow_ArduSensor_Learning_Kit)


<!-- catalogue-blocks:start -->
## Functional blocks

A0 and A1 drive bargraph segments. The remaining analog pins reach individual contacts. D9 feeds SG1. R4 and R5 return the ten cathodes.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 98 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | A2 tap | A2 reaches JP11 pin 3 directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | A5 tap | A5 reaches JP11 pin 6 directly. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | A3 tap | A3 reaches JP11 pin 4 directly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | A4 tap | A4 reaches JP11 pin 5 directly. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B10) | Series outputs | Pins 1, 3 and 4 reach D3, D6 and D5 via R1, R3 and R2. Pin 2 returns ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B15) | Analog row | A0 and A1 drive D1. A2 to A5 break out to JP1 through JP4. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B16) | Host supply | 5V and ground feed the auxiliary headers. RESET reaches S1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B17) | Lower outputs | D2, D4 and D7 drive D1. D3, D5 and D6 feed JP15 through resistors. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B18) | Upper outputs | D9 drives the buzzer. D8 and D10 to D13 drive the bargraph. |
<!-- catalogue-blocks:end -->
