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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_ardu_sensor_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [shield](../../navigation/board_pattern/input/shield/README.md) / [sparkfun](../../navigation/board_pattern/input/shield/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Ardu Sensor Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Drive](#drive-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bar graph](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [led_matrix](../../navigation/functional_block/indicator/led_matrix/README.md) / [sparkfun](../../navigation/functional_block/indicator/led_matrix/sparkfun/README.md) / [spar_31485b](../../navigation/functional_block/indicator/led_matrix/sparkfun/spar_31485b/README.md) | D1 LED_BARGRAPH_10 (unmatched) · R4 330 (unmatched) · R5 330 (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 330](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_31485b](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_31485b/README.md) | R1 330 (unmatched) |
| [B3 · 330](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_31485b_b3](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_31485b_b3/README.md) | R2 330 (unmatched) |
| [B4 · 330](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_31485b_b4](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_31485b_b4/README.md) | R3 330 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_31485b](../../navigation/functional_block/audio/buzzer/sparkfun/spar_31485b/README.md) | SG1 BUZZERPTH (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · A2 tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b](../../navigation/functional_block/connector/header/sparkfun/spar_31485b/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · A5 tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b7](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b7/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · A3 tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b8](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b8/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · A4 tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b9](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b9/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Series outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b10](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b10/README.md) | [JP15 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Sensor rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b11](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b11/README.md) | [JP5 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B12 · Sensor rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b11](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b11/README.md) | [JP6 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B13 · Sensor rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b11](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b11/README.md) | [JP7 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B14 · Sensor rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b11](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b11/README.md) | [JP8 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B15 · Analog row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5abc24_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5abc24_b6/README.md) | [JP11 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B16 · Host supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b16](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b16/README.md) | [JP12 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B17 · Lower outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b17](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b17/README.md) | [JP13 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B18 · Upper outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_31485b_b18](../../navigation/functional_block/connector/header/sparkfun/spar_31485b_b18/README.md) | [JP14 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=31485b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_31485b](../../navigation/functional_block/programming/reset/sparkfun/spar_31485b/README.md) | S1 SWITCH-MOMENTARY-2PTH (unmatched) |
<!-- square:end -->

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
