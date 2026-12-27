# Hardware/ISP_Pogo_Board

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

OOMP matched **4 of 9 eligible references (44.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3, JP4, JP5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | M03X2POGO_PINS | 2X3_POGO | No supported OOMP component family could be inferred. |
| J2 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| J3 | M03X2POGO_PINS | 2X3_POGO | No supported OOMP component family could be inferred. |
| J4 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP1 | M06POLAR | MOLEX-1X6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ISP_Pogo_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_isp_pogo_board_isp_pogo_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming_adapter](../../navigation/board_pattern/programming_adapter/README.md) / [sparkfun](../../navigation/board_pattern/programming_adapter/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ISP Pogo Board modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Programming](#programming-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_d278ad](../../navigation/functional_block/connector/contact/sparkfun/spar_d278ad/README.md) | J4 JST_2MM_MALE (unmatched) |
| [B2 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_d278ad_b2](../../navigation/functional_block/connector/contact/sparkfun/spar_d278ad_b2/README.md) | J1 M03X2POGO_PINS (unmatched) |
| [B3 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_d278ad_b3](../../navigation/functional_block/connector/contact/sparkfun/spar_d278ad_b3/README.md) | J3 M03X2POGO_PINS (unmatched) |
| [B4 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d278ad](../../navigation/functional_block/connector/header/sparkfun/spar_d278ad/README.md) | JP1 M06POLAR (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d278ad&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_d278ad](../../navigation/functional_block/programming/debug_port/sparkfun/spar_d278ad/README.md) | J2 AVR_SPI_PRG_6NS (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 28 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
