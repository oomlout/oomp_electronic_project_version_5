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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [led_ring](../../navigation/board_pattern/lighting/led_ring/README.md) / [example_0001](../board_pattern_lighting_led_ring/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="LED Ring Coder modules">](oomp_normalized/presentation/module_square.svg)

[Illuminated encoder](#circuit-1) | [Segment](#circuit-2) | [Series resistor](#circuit-3) | [Enable](#circuit-4) | [Power and data header](#circuit-5) | [Encoder and RGB header](#circuit-6) | [Shift register](#circuit-7) | [VCC rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Illuminated encoder · U1 · ENCODER_RGB

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Illuminated encoder · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_encoder](../../navigation/functional_block/input/illuminated_encoder/README.md) / [example_0001](../functional_block_input_illuminated_encoder/example/example_0001/README.md) | U1 ENCODER_RGB (unmatched) · [R17 180](https://oom.lt/electronic_resistor_0603_180_ohm) · [R18 180](https://oom.lt/electronic_resistor_0603_180_ohm) · [R19 300](https://oom.lt/electronic_resistor_0603_300_ohm) · [R20 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Segment · LED1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Segment · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [example_0010](../functional_block_display_segment/example/example_0010/README.md) | LED1 RED (unmatched) |

<a name="circuit-3"></a>
### Series resistor · 16 × 300

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0032](../functional_block_drive_series_resistor/example/example_0032/README.md) | [R1 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B4 · Series resistor · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0042](../functional_block_drive_series_resistor/example/example_0042/README.md) | [R10 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B5 · Series resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0043](../functional_block_drive_series_resistor/example/example_0043/README.md) | [R11 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B6 · Series resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0044](../functional_block_drive_series_resistor/example/example_0044/README.md) | [R12 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B7 · Series resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0045](../functional_block_drive_series_resistor/example/example_0045/README.md) | [R13 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B8 · Series resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0046](../functional_block_drive_series_resistor/example/example_0046/README.md) | [R14 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B9 · Series resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0047](../functional_block_drive_series_resistor/example/example_0047/README.md) | [R15 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B10 · Series resistor · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0033](../functional_block_drive_series_resistor/example/example_0033/README.md) | [R16 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B11 · Series resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0034](../functional_block_drive_series_resistor/example/example_0034/README.md) | [R2 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B12 · Series resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0035](../functional_block_drive_series_resistor/example/example_0035/README.md) | [R3 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B13 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0036](../functional_block_drive_series_resistor/example/example_0036/README.md) | [R4 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B14 · Series resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0037](../functional_block_drive_series_resistor/example/example_0037/README.md) | [R5 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B15 · Series resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0038](../functional_block_drive_series_resistor/example/example_0038/README.md) | [R6 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B16 · Series resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0039](../functional_block_drive_series_resistor/example/example_0039/README.md) | [R7 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B17 · Series resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0040](../functional_block_drive_series_resistor/example/example_0040/README.md) | [R8 300](https://oom.lt/electronic_resistor_0603_300_ohm) |
| [B18 · Series resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0041](../functional_block_drive_series_resistor/example/example_0041/README.md) | [R9 300](https://oom.lt/electronic_resistor_0603_300_ohm) |

<a name="circuit-4"></a>
### Enable · 2 × JUMPER-2SMD-NC

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Enable · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0005](../functional_block_configuration_enable/example/example_0005/README.md) | JP10 JUMPER-2SMD-NC (unmatched) |
| [B20 · Enable · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0006](../functional_block_configuration_enable/example/example_0006/README.md) | JP7 JUMPER-2SMD-NC (unmatched) |

<a name="circuit-5"></a>
### Power and data header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1762](../functional_block_connector_header/example/example_1762/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Encoder and RGB header · JP9 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Encoder and RGB header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1763](../functional_block_connector_header/example/example_1763/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP9 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-7"></a>
### Shift register · 2 × 74LS595D

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Shift register · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0009](../functional_block_logic_shift_register/example/example_0009/README.md) | IC1 74LS595D (unmatched) |
| [B24 · Shift register · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [example_0010](../functional_block_logic_shift_register/example/example_0010/README.md) | IC2 74LS595D (unmatched) |

<a name="circuit-8"></a>
### VCC rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=45de4d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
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
