# Hardware/LED-RingCoder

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

OOMP matched **26 of 30 eligible references (86.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R19 | 17 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17, R18 | 2 | [`electronic_resistor_0603_180_ohm`](https://oom.lt/electronic_resistor_0603_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R20 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| IC2 | 74595DLS | SO16 | No supported OOMP component family could be inferred. |
| LED1 | RED | LED_RING | Component family was inferred, but package size was not. |
| U1 | ENCODER_RGB | ENCODER_LED_RGB | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_RingCoder_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_ring_coder_breakout_led_ring_coder_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [led_ring](../../navigation/board_pattern/lighting/led_ring/README.md) / [sparkfun](../../navigation/board_pattern/lighting/led_ring/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="LED Ring Coder modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Display](#display-blocks) | [Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RGB encoder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_encoder](../../navigation/functional_block/input/illuminated_encoder/README.md) / [sparkfun](../../navigation/functional_block/input/illuminated_encoder/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/input/illuminated_encoder/sparkfun/spar_45de4d/README.md) | U1 ENCODER_RGB (unmatched) · [R17 180](https://oom.lt/electronic_resistor_0603_180_ohm) · [R18 180](https://oom.lt/electronic_resistor_0603_180_ohm) · [R19 300](https://oom.lt/electronic_resistor_0603_300_ohm) · [R20 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/display/segment/sparkfun/spar_45de4d/README.md) | LED1 RED (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d/README.md) | [R1 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B4 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b4](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b4/README.md) | [R10 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B5 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b5](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b5/README.md) | [R11 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B6 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b6](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b6/README.md) | [R12 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B7 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b7](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b7/README.md) | [R13 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B8 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b8](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b8/README.md) | [R14 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B9 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b9](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b9/README.md) | [R15 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B10 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b10](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b10/README.md) | [R16 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B11 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b11](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b11/README.md) | [R2 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B12 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b12](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b12/README.md) | [R3 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B13 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b13](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b13/README.md) | [R4 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B14 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b14](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b14/README.md) | [R5 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B15 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b15](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b15/README.md) | [R6 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B16 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b16](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b16/README.md) | [R7 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B17 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b17](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b17/README.md) | [R8 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B18 · 300](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/drive/series_resistor/sparkfun/README.md) / [spar_45de4d_b18](../../navigation/functional_block/drive/series_resistor/sparkfun/spar_45de4d_b18/README.md) | [R9 300](https://oom.lt/electronic_resistor_0603_300_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/configuration/enable/sparkfun/spar_45de4d/README.md) | JP10 JUMPER-2SMD-NC (unmatched) |
| [B20 · Enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable/sparkfun/README.md) / [spar_45de4d_b20](../../navigation/functional_block/configuration/enable/sparkfun/spar_45de4d_b20/README.md) | JP7 JUMPER-2SMD-NC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Ring shift control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/connector/header/sparkfun/spar_45de4d/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B22 · Encoder and RGB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_45de4d_b22](../../navigation/functional_block/connector/header/sparkfun/spar_45de4d_b22/README.md) | [JP9 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Shift register](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/sparkfun/README.md) / [spar_45de4d](../../navigation/functional_block/logic/shift_register/sparkfun/spar_45de4d/README.md) | IC1 74LS595D (unmatched) |
| [B24 · Shift register](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/sparkfun/README.md) / [spar_45de4d_b24](../../navigation/functional_block/logic/shift_register/sparkfun/spar_45de4d_b24/README.md) | IC2 74LS595D (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 QH* feeds IC2. R1 through R16 feed LED1 segments. R10 and R11 connect segments 11 and 10 respectively. The RGB encoder has a separate interface.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 121 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | Ring shift control | DAT enters IC1. CLK, LATCH, EN and CLEAR reach both registers. Check JP7 and JP10. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B22) | Encoder and RGB | A, B and SWITCH reach U1. BLUE, GREEN and RED pass R17, R18 and R19. |
<!-- catalogue-blocks:end -->
