# Hardware/SparkFunLargeDigitDriver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_large_digit_driver_spark_fun_large_digit_driver_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 23 eligible references (87.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 28 footprints. The last render placed 8 component models. Check model coverage for JP3, JP10, JP13, JP8, JP1, JP7, JP4, JP5, JP9, JP6, JP2, U1, JP14, JP11, JP12.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP14 | 12 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0603_15_ohm`](https://oom.lt/electronic_resistor_0603_15_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| JP13 | M06SMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | TPIC6C596 | SO016 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Large_Digit_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_large_digit_driver_spark_fun_large_digit_driver_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [seven_segment](../../navigation/board_pattern/display/seven_segment/README.md) / [example_0007](../board_pattern_display_seven_segment/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Large Digit Driver modules">](oomp_normalized/presentation/module_square.svg)

[Led driver](#circuit-1) | [Series resistor](#circuit-2) | [Castellated](#circuit-3) | [Power and data header](#circuit-4)

<a name="circuit-1"></a>
### Led driver · U1 · TPIC6C596

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [tpic6c596](../../navigation/functional_block/display/led_driver/tpic6c596/README.md) / [example_0001](../functional_block_display_led_driver_tpic6c596/example/example_0001/README.md) | U1 TPIC6C596 (unmatched) |

<a name="circuit-2"></a>
### Series resistor · 8 × 15

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0048](../functional_block_drive_series_resistor/example/example_0048/README.md) | [R1 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B3 · Series resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0049](../functional_block_drive_series_resistor/example/example_0049/README.md) | [R2 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B4 · Series resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0050](../functional_block_drive_series_resistor/example/example_0050/README.md) | [R3 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B5 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0051](../functional_block_drive_series_resistor/example/example_0051/README.md) | [R4 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B6 · Series resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0052](../functional_block_drive_series_resistor/example/example_0052/README.md) | [R5 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B7 · Series resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0053](../functional_block_drive_series_resistor/example/example_0053/README.md) | [R6 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B8 · Series resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0054](../functional_block_drive_series_resistor/example/example_0054/README.md) | [R7 15](https://oom.lt/electronic_resistor_0603_15_ohm) |
| [B9 · Series resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0055](../functional_block_drive_series_resistor/example/example_0055/README.md) | [R8 15](https://oom.lt/electronic_resistor_0603_15_ohm) |

<a name="circuit-3"></a>
### Castellated · 10 × M01PTH_LONGPAD · 2 × Anchor

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Castellated · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0025](../functional_block_connector_castellated/example/example_0025/README.md) | [JP14 Anchor](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Castellated · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0025](../functional_block_connector_castellated/example/example_0025/README.md) | [JP3 Anchor](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Castellated · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0026](../functional_block_connector_castellated/example/example_0026/README.md) | [JP1 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Castellated · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0027](../functional_block_connector_castellated/example/example_0027/README.md) | [JP10 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Castellated · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0028](../functional_block_connector_castellated/example/example_0028/README.md) | [JP11 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Castellated · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0028](../functional_block_connector_castellated/example/example_0028/README.md) | [JP12 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Castellated · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0029](../functional_block_connector_castellated/example/example_0029/README.md) | [JP4 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Castellated · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0030](../functional_block_connector_castellated/example/example_0030/README.md) | [JP5 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B18 · Castellated · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0031](../functional_block_connector_castellated/example/example_0031/README.md) | [JP6 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · Castellated · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0032](../functional_block_connector_castellated/example/example_0032/README.md) | [JP7 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Castellated · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0033](../functional_block_connector_castellated/example/example_0033/README.md) | [JP8 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B21 · Castellated · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [castellated](../../navigation/functional_block/connector/castellated/README.md) / [example_0034](../functional_block_connector_castellated/example/example_0034/README.md) | [JP9 M01PTH_LONGPAD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-4"></a>
### Power and data header · 2 × 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Power and data header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2610](../functional_block_connector_header/example/example_2610/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP13 M06SMD (unmatched) |
| [B23 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=befe20&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2611](../functional_block_connector_header/example/example_2611/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 M06SMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP4 to JP10 sit on the outline with S0 to S7. JP3 and JP14 are unassigned anchors. JP13 takes serial data and JP2 carries the cascade output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP13](oomp_normalized/presentation/functional_blocks.html#B22) | Digit shift input | SER_IN reaches U1 alongside CLOCK, LATCH, 5V, 12V and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Digit shift output | SER_OUT reaches U1 alongside CLOCK, LATCH, 5V, 12V and GND. |
<!-- catalogue-blocks:end -->
