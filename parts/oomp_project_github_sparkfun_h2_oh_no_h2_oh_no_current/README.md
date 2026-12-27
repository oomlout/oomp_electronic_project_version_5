# hardware/H2OhNo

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

OOMP matched **6 of 12 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY20PTH | BATTCOM_20MM_PTH | No supported OOMP component family could be inferred. |
| C6 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT | No supported OOMP component family could be inferred. |
| SG1 | Buzzer | BUZZER-12MM | No supported OOMP component family could be inferred. |
| U2 | TINY85-20-DIP | DIP08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/H2OhNo)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_h2_oh_no_h2_oh_no_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [water](../../navigation/board_pattern/sensor_breakout/water/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/water/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="H2 Oh No modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Audio](#audio-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TINY85-20-DIP](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/spar_9c2947/README.md) | U2 TINY85-20-DIP (unmatched) · C6 0.1uF (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/audio/buzzer/sparkfun/spar_9c2947/README.md) | SG1 Buzzer (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_9c2947/README.md) | BAT1 BATTERY20PTH (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sensor](../../navigation/functional_block/connector/sensor/README.md) / [sparkfun](../../navigation/functional_block/connector/sensor/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/connector/sensor/sparkfun/spar_9c2947/README.md) | [JP3 Water Sensor](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/indicator/status/sparkfun/spar_9c2947/README.md) | LED1 LED5MM (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_9c2947/README.md) | S1 Power (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c2947&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_9c2947](../../navigation/functional_block/programming/debug_port/sparkfun/spar_9c2947/README.md) | [JP4 ISP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 pairs D2 with ground. JP4 shares D2 and the two buzzer lines D0 and D1 for programming. U2 value names TINY85 in the ATTINY45 device family.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 27 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Digital I/O | Connect external digital inputs or outputs · Exposes D2, GND · connects to JP4 ISP / U2 TINY85-20-DIP |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Digital I/O | Connect external digital inputs or outputs · Exposes D0, D1, D2, GND, RESET, VCC · connects to U2 TINY85-20-DIP / SG1 Buzzer |
<!-- catalogue-blocks:end -->
