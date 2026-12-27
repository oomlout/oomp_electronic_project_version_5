# Hardware/AT42QT1010_Capacitive_Touch_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_at42_qt1010_capacitive_touch_breakout_at42_qt1010_capacitive_touch_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 19 eligible references (68.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 28 footprints. The last render placed 7 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED1 | 1 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_200_ohm`](https://oom.lt/electronic_resistor_0603_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP6 | SMD | 1X04_SMD_RA_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP7 | JUMPER-SMT_2_NC_PASTE_SILK | SMT-JUMPER_2_NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| JP8 | JUMPER-SMT_3_1-NC_PASTE_SILK | SMT-JUMPER_3_1-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| JP9 | M01SMD-4.5X1.5 | PAD-1.5X4.5 | No supported OOMP component family could be inferred. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | AT42QT1010 - UDFN | UDFN_USON_8_PAD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/AT42QT1010_Capacitive_Touch_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_at42_qt1010_capacitive_touch_breakout_at42_qt1010_capacitive_touch_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [touch](../../navigation/board_pattern/input/touch/README.md) / [sparkfun](../../navigation/board_pattern/input/touch/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="AT42 QT1010 Capacitive Touch Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Touch sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [at42qt1010](../../navigation/functional_block/input/touch/at42qt1010/README.md) / [sparkfun](../../navigation/functional_block/input/touch/at42qt1010/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/input/touch/at42qt1010/sparkfun/spar_ff5647/README.md) | U1 AT42QT1010 - UDFN (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LED sink](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/indicator/activity/sparkfun/spar_ff5647/README.md) | [LED1 Green](https://oom.lt/electronic_led_1206_bottom_green) · [R3 200](https://oom.lt/electronic_resistor_0603_200_ohm) · Q1 600mA/40V (unmatched) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C3 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/configuration/mode/sparkfun/spar_ff5647/README.md) | JP8 JUMPER-SMT_3_1-NC_PASTE_SILK (unmatched) |
| [B4 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_ff5647/README.md) | JP7 JUMPER-SMT_2_NC_PASTE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/connector/contact/sparkfun/spar_ff5647/README.md) | JP9 M01SMD-4.5X1.5 (unmatched) |
| [B6 · Sensor plate](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ff5647](../../navigation/functional_block/connector/header/sparkfun/spar_ff5647/README.md) | [JP5 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Touch output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ff5647_b7](../../navigation/functional_block/connector/header/sparkfun/spar_ff5647_b7/README.md) | [J1 CONN_04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Touch output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff5647&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ff5647_b8](../../navigation/functional_block/connector/header/sparkfun/spar_ff5647_b8/README.md) | JP6 SMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP7 can link OUT and LED. JP8 puts SYNC/MODE between GND and VCC choices. JP5 and JP9 share PAD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B6) | Sensor plate | PAD reaches SNSK via R1 and shares the JP9 land. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch output | OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B8) | Touch output | OUT comes from U1. LED controls Q1 via R2. JP7 may link them. Header pin order differs. |
<!-- catalogue-blocks:end -->
