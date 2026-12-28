# Hardware/Tri-color LED Breakout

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

OOMP matched **5 of 17 eligible references (29.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED1 | Red | LED10MM | Component family was inferred, but package size was not. |
| LED2 | Green | LED10MM | Component family was inferred, but package size was not. |
| LED3 | Blue | LED10MM | Component family was inferred, but package size was not. |
| Q1 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| Q3 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| R1 | 36 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R2 | 22 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R3 | 22 | AXIAL-0.4 | Component family was inferred, but package size was not. |
| R4 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R6 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tri-Color_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e683d8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tri_color_breakout_tri_color_led_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [rgb](../../navigation/board_pattern/lighting/rgb/README.md) / [example_0003](../board_pattern_lighting_rgb/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Tri color LED Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Low side transistor](#circuit-1) | [RGB control header](#circuit-2)

<a name="circuit-1"></a>
### Low side transistor · 3 × 2N3904

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Low side transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e683d8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [example_0010](../functional_block_drive_low_side_transistor/example/example_0010/README.md) | Q1 2N3904 (unmatched) · R4 330 (unmatched) · LED1 Red (unmatched) · R1 36 (unmatched) |
| [B2 · Low side transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e683d8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [example_0011](../functional_block_drive_low_side_transistor/example/example_0011/README.md) | Q2 2N3904 (unmatched) · R5 330 (unmatched) · LED2 Green (unmatched) · R2 22 (unmatched) |
| [B3 · Low side transistor · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e683d8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_transistor](../../navigation/functional_block/drive/low_side_transistor/README.md) / [example_0012](../functional_block_drive_low_side_transistor/example/example_0012/README.md) | Q3 2N3904 (unmatched) · R6 330 (unmatched) · LED3 Blue (unmatched) · R3 22 (unmatched) |

<a name="circuit-2"></a>
### RGB control header · JP6 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RGB control header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e683d8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2834](../functional_block_connector_header/example/example_2834/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP6 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three individual 10 mm LED footprints. Red uses 36 ohms. Green and blue each use 22 ohms.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B4) | RGB control | RED, GRN and BLU control three transistor bases through R4 to R6. Pins 4 and 5 supply GND and 5V. |
<!-- catalogue-blocks:end -->
