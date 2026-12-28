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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [game](../../navigation/board_pattern/controller/game/README.md) / [example_0003](../board_pattern_controller_game/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Binary Blaster modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0515/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0360/README.md) |

[Reset](#circuit-1) | [Microcontroller](#circuit-2) | [Segment](#circuit-3) | [Buzzer](#circuit-4) | [Holder](#circuit-5) | [Strap](#circuit-6) | [UART header](#circuit-7) | [Illuminated switch](#circuit-8) | [Switch](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Debug port](#circuit-11)

<a name="circuit-1"></a>
### Reset · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0221](../functional_block_programming_reset/example/example_0221/README.md) | R1 10K (unmatched) · C2 0.1uF (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U$7 · AVR-MEGA8-P-KEYED-14

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U$7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [example_0002](../functional_block_controller_microcontroller_avr/example/example_0002/README.md) | U$7 AVR-MEGA8-P-KEYED-14 (unmatched) |

<a name="circuit-3"></a>
### Segment · 2 × 7-SEGMENT-DISPLAY-1"-REDEZ

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Segment · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [example_0015](../functional_block_display_segment/example/example_0015/README.md) | U$1 7-SEGMENT-DISPLAY-1"-REDEZ (unmatched) |
| [B4 · Segment · U$6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [example_0016](../functional_block_display_segment/example/example_0016/README.md) | U$6 7-SEGMENT-DISPLAY-1"-REDEZ (unmatched) |

<a name="circuit-4"></a>
### Buzzer · SG1 · BUZZER

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0024](../functional_block_audio_buzzer/example/example_0024/README.md) | SG1 BUZZER (unmatched) |

<a name="circuit-5"></a>
### Holder · 2 × AA

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Holder · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0010](../functional_block_battery_holder/example/example_0010/README.md) | BAT1 AA (unmatched) |
| [B7 · Holder · BAT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [example_0011](../functional_block_battery_holder/example/example_0011/README.md) | BAT2 AA (unmatched) |

<a name="circuit-6"></a>
### Strap · 8 × JUMPER-3SMD

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1147](../functional_block_configuration_strap/example/example_1147/README.md) | JP10 JUMPER-3SMD (unmatched) |
| [B9 · Strap · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1154](../functional_block_configuration_strap/example/example_1154/README.md) | JP11 JUMPER-3SMD (unmatched) |
| [B10 · Strap · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1148](../functional_block_configuration_strap/example/example_1148/README.md) | JP12 JUMPER-3SMD (unmatched) |
| [B11 · Strap · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1149](../functional_block_configuration_strap/example/example_1149/README.md) | JP13 JUMPER-3SMD (unmatched) |
| [B12 · Strap · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1150](../functional_block_configuration_strap/example/example_1150/README.md) | JP14 JUMPER-3SMD (unmatched) |
| [B13 · Strap · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1151](../functional_block_configuration_strap/example/example_1151/README.md) | JP4 JUMPER-3SMD (unmatched) |
| [B14 · Strap · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1152](../functional_block_configuration_strap/example/example_1152/README.md) | JP8 JUMPER-3SMD (unmatched) |
| [B15 · Strap · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1153](../functional_block_configuration_strap/example/example_1153/README.md) | JP9 JUMPER-3SMD (unmatched) |

<a name="circuit-7"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2980](../functional_block_connector_header/example/example_2980/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 Serial](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### Illuminated switch · 4 × SWITCH-MOMENTARY-LEDEZ

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Illuminated switch · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0006](../functional_block_input_illuminated_switch/example/example_0006/README.md) | S3 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B18 · Illuminated switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0007](../functional_block_input_illuminated_switch/example/example_0007/README.md) | S4 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B19 · Illuminated switch · S5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0008](../functional_block_input_illuminated_switch/example/example_0008/README.md) | S5 SWITCH-MOMENTARY-LEDEZ (unmatched) |
| [B20 · Illuminated switch · S6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [example_0009](../functional_block_input_illuminated_switch/example/example_0009/README.md) | S6 SWITCH-MOMENTARY-LEDEZ (unmatched) |

<a name="circuit-9"></a>
### Switch · Power · SWITCH-SPDTKIT

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0729](../functional_block_input_switch/example/example_0729/README.md) | S1 Power (unmatched) |
| [B22 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0730](../functional_block_input_switch/example/example_0730/README.md) | S2 SWITCH-SPDTKIT (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1432](../functional_block_power_supply_bypass/example/example_1432/README.md) | C1 0.1uF (unmatched) |

<a name="circuit-11"></a>
### Debug port · JP3 · AVR_SPI_PRG_6NS

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Debug port · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f95a45&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0060](../functional_block_programming_debug_port/example/example_0060/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP3 AVR_SPI_PRG_6NS (unmatched) |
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
