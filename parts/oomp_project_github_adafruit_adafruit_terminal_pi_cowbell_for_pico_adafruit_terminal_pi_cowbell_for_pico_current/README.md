# Adafruit Terminal PiCowbell for Pico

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 139 other references. The PCB contains 141 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP5, JP6 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$5, U$7, U$8, U$9 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CB1 | PICOWBELL_THM | PICOWBELL_THM | Component family was inferred, but package size was not. |
| E$1 | — | ADAFRUIT_3.5MM | No supported OOMP component family could be inferred. |
| SW1 | RA Tact | SPST_TACTILE_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Terminal-PiCowbell-for-Pico)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_pi_cowbell_for_pico_adafruit_terminal_pi_cowbell_for_pico_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [terminal](../../navigation/board_pattern/adapter/terminal/README.md) / [adafruit](../../navigation/board_pattern/adapter/terminal/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Terminal Pi Cowbell for Pico modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Input](#input-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5d81ff](../../navigation/functional_block/connector/header/adafruit/adaf_5d81ff/README.md) | [JP3 1x10_254mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B2 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5d81ff_b2](../../navigation/functional_block/connector/header/adafruit/adaf_5d81ff_b2/README.md) | [JP4 1x10_254mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B3 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5d81ff_b3](../../navigation/functional_block/connector/header/adafruit/adaf_5d81ff_b3/README.md) | [JP5 1x10_254mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5d81ff_b4](../../navigation/functional_block/connector/header/adafruit/adaf_5d81ff_b4/README.md) | [JP6 1x10_254mm](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B5 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2174e1](../../navigation/functional_block/connector/header/adafruit/adaf_2174e1/README.md) | [JP1 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B6 · Pico I/O and power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2174e1_b2](../../navigation/functional_block/connector/header/adafruit/adaf_2174e1_b2/README.md) | [JP2 HEADER-1X20_70MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B7 · Stemma qt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_2174e1](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_2174e1/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B8 · Picowbell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [picowbell](../../navigation/functional_block/connector/picowbell/README.md) / [adafruit](../../navigation/functional_block/connector/picowbell/adafruit/README.md) / [adaf_2174e1](../../navigation/functional_block/connector/picowbell/adafruit/adaf_2174e1/README.md) | CB1 PICOWBELL_THM (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d81ff&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_2174e1](../../navigation/functional_block/input/switch/adafruit/adaf_2174e1/README.md) | SW1 RA Tact (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CB1 exposes digital and analog Pico contacts with separate VBUS and VSYS. SW1 pulls RESET to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Digital I/O | IO0–15 reach CB1 and terminal groups JP3/4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Pico I/O and power | IO16–22, AD0–2, VREF, reset and supply contacts fan out from CB1. |
| [CB1](oomp_normalized/presentation/functional_blocks.html#B8) | Pico terminal adapter | IO0 to IO22 and AD0 to AD2 reach terminal rows alongside VREF, VBUS and VSYS. |
<!-- catalogue-blocks:end -->
