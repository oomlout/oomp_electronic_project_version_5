# Hardware/Binary_Blaster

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

OOMP matched **5 of 21 eligible references (23.8%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP5, JP6, JP7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| JP3 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| R1 | 10K | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S3 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S4 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S5 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S6 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| SG1 | BUZZER | BUZZER-12MM-KIT | No supported OOMP component family could be inferred. |
| U$1 | 7-SEGMENT-DISPLAY-1"-REDEZ | 7-SEGMENT-1_PTH-EZ | No supported OOMP component family could be inferred. |
| U$6 | 7-SEGMENT-DISPLAY-1"-REDEZ | 7-SEGMENT-1_PTH-EZ | No supported OOMP component family could be inferred. |
| U$7 | AVR-MEGA8-P-KEYED-14 | DIL28-3_KEYED-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Binary_Blaster)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_binary_blaster_binary_blaster_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [game](../../navigation/board_pattern/controller/game/README.md) / [sparkfun](../../navigation/board_pattern/controller/game/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Binary Blaster modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Audio](#audio-blocks) | [Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Serial reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/programming/reset/sparkfun/spar_f95a45/README.md) | R1 10K (unmatched) · C2 0.1uF (unmatched) |
| [B24 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/programming/debug_port/sparkfun/spar_f95a45/README.md) | JP3 AVR_SPI_PRG_6NS (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · AVR-MEGA8-P-KEYED-14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/avr/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/controller/microcontroller/avr/sparkfun/spar_f95a45/README.md) | U$7 AVR-MEGA8-P-KEYED-14 (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 7-SEGMENT-DISPLAY-1"-REDEZ](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/display/segment/sparkfun/spar_f95a45/README.md) | U$1 7-SEGMENT-DISPLAY-1"-REDEZ (unmatched) |
| [B4 · 7-SEGMENT-DISPLAY-1"-REDEZ](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_f95a45_b4](../../navigation/functional_block/display/segment/sparkfun/spar_f95a45_b4/README.md) | U$6 7-SEGMENT-DISPLAY-1"-REDEZ (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/audio/buzzer/sparkfun/spar_f95a45/README.md) | SG1 BUZZER (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/battery/holder/sparkfun/spar_f95a45/README.md) | BAT1 AA (unmatched) |
| [B7 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_f95a45_b7](../../navigation/functional_block/battery/holder/sparkfun/spar_f95a45_b7/README.md) | BAT2 AA (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45/README.md) | JP10 JUMPER-3SMD (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b9](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b9/README.md) | JP11 JUMPER-3SMD (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b10](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b10/README.md) | JP12 JUMPER-3SMD (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b11](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b11/README.md) | JP13 JUMPER-3SMD (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b12/README.md) | JP14 JUMPER-3SMD (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b13/README.md) | JP4 JUMPER-3SMD (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b14/README.md) | JP8 JUMPER-3SMD (unmatched) |
| [B15 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_f95a45_b15](../../navigation/functional_block/configuration/strap/sparkfun/spar_f95a45_b15/README.md) | JP9 JUMPER-3SMD (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/connector/header/sparkfun/spar_f95a45/README.md) | [JP1 Serial](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_switch/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/input/illuminated_switch/sparkfun/spar_f95a45/README.md) | S3 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B18 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_switch/sparkfun/README.md) / [spar_f95a45_b18](../../navigation/functional_block/input/illuminated_switch/sparkfun/spar_f95a45_b18/README.md) | S4 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B19 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_switch/sparkfun/README.md) / [spar_f95a45_b19](../../navigation/functional_block/input/illuminated_switch/sparkfun/spar_f95a45_b19/README.md) | S5 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B20 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_switch/sparkfun/README.md) / [spar_f95a45_b20](../../navigation/functional_block/input/illuminated_switch/sparkfun/spar_f95a45_b20/README.md) | S6 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/input/switch/sparkfun/spar_f95a45/README.md) | S1 Power (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_f95a45_b22](../../navigation/functional_block/input/switch/sparkfun/spar_f95a45_b22/README.md) | S2 SWITCH-SPDTKIT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f95a45/README.md) | C1 0.1uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

C, D and E serve segments and ISP. JP9 has a ground stroke across two pads. Check the illuminated switches and jumper states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | Serial access | RX-I and TX-O reach the AVR. DTR couples through C2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | AVR serial programming | Programming lines C, D and E also serve segments. RESET, 3.3 V and ground complete the row. |
<!-- catalogue-blocks:end -->
