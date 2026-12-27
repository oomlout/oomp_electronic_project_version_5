# Adafruit Terminal FeatherWing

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

OOMP matched **6 of 20 eligible references (30.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3, U$4, U$5 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING_NODIM | FEATHERWING_DIM | No supported OOMP component family could be inferred. |
| S2 | OS102011MA1Q | OS102011MA1Q | No supported OOMP component family could be inferred. |
| X1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X2 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X3 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X4 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |
| X5 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X6 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X7 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X8 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X9 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X10 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X11 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |
| X12 | TERMBLOCK_1X3 | TERMBLOCK_1X3-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Terminal-Block-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_feather_wing_pcb_adafruit_terminal_feather_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [terminal](../../navigation/board_pattern/adapter/terminal/README.md) / [adafruit](../../navigation/board_pattern/adapter/terminal/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Terminal Feather Wing modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Input](#input-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_b3aa8c](../../navigation/functional_block/connector/feather/adafruit/adaf_b3aa8c/README.md) | MS1 FEATHERWING_NODIM (unmatched) |
| [B2 · Feather bus row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b3aa8c](../../navigation/functional_block/connector/header/adafruit/adaf_b3aa8c/README.md) | [JP1 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B3 · Feather signal row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_b3aa8c_b3](../../navigation/functional_block/connector/header/adafruit/adaf_b3aa8c_b3/README.md) | [JP3 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B4 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c/README.md) | X1 TERMBLOCK_1X2 (unmatched) |
| [B5 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b5](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b5/README.md) | X2 TERMBLOCK_1X2 (unmatched) |
| [B6 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b6](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b6/README.md) | X3 TERMBLOCK_1X2 (unmatched) |
| [B7 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b7](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b7/README.md) | X4 TERMBLOCK_1X2 (unmatched) |
| [B8 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b8](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b8/README.md) | X10 TERMBLOCK_1X3 (unmatched) |
| [B9 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b9](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b9/README.md) | X11 TERMBLOCK_1X3 (unmatched) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b10](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b10/README.md) | X12 TERMBLOCK_1X3 (unmatched) |
| [B11 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b11](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b11/README.md) | X5 TERMBLOCK_1X3 (unmatched) |
| [B12 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b12](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b12/README.md) | X6 TERMBLOCK_1X3 (unmatched) |
| [B13 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b13](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b13/README.md) | X7 TERMBLOCK_1X3 (unmatched) |
| [B14 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b14](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b14/README.md) | X8 TERMBLOCK_1X3 (unmatched) |
| [B15 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_b3aa8c_b15](../../navigation/functional_block/connector/terminal/adafruit/adaf_b3aa8c_b15/README.md) | X9 TERMBLOCK_1X3 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b3aa8c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_b3aa8c](../../navigation/functional_block/input/switch/adafruit/adaf_b3aa8c/README.md) | S2 OS102011MA1Q (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The Feather contacts fan out to twelve terminal groups. S2 can ground ENABLE. Check the contact labelled NC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B1) | Feather terminal adapter | Feather pins fan out to terminal groups including SCL and SDA. S2 can ground ENABLE. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Feather bus row | SCL/SDA share this row with USB, VBAT, enable and GPIO fanout. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B3) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
<!-- catalogue-blocks:end -->
