# Hardware/GNSS_Chip_Antenna_Evaluation_Board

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

OOMP matched **20 of 26 eligible references (76.9%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 74 footprints. Assembly placement coverage is unavailable. The match total includes 13 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2, J3, J4, J5, J6 | 6 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP5, JP6, U$1, U$2, U$3, U$4, U$5, U$6, U$7, U$9, U$10 | 13 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Y2 | PUCK | TE_PUCK | No supported OOMP component family could be inferred. |
| Y3 | CUBE | MOLEX_GNSS_CUBE | No supported OOMP component family could be inferred. |
| Y4 | CHIP | MOLEX_GNSS_CHIP | No supported OOMP component family could be inferred. |
| Y5 | MOLDED | MLOEX_GNSS_MOLDED | No supported OOMP component family could be inferred. |
| Y6 | W3062A | W3062A | No supported OOMP component family could be inferred. |
| Y7 | W3011 | W3011 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/GNSS_Chip_Antenna_Evaluation_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gnss_chip_antenna_evaluation_board_gnss_chip_antenna_evaluation_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [antenna](../../navigation/board_pattern/antenna/README.md) / [evaluation](../../navigation/board_pattern/antenna/evaluation/README.md) / [sparkfun](../../navigation/board_pattern/antenna/evaluation/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="GNSS Chip Antenna Evaluation Board modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Connector](#connector-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Chip feed](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d/README.md) | Y4 CHIP (unmatched) · [R1 0](https://oom.lt/electronic_resistor_0402_0_ohm) |
| [B2 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d_b2](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d_b2/README.md) | Y3 CUBE (unmatched) |
| [B3 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d_b3](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d_b3/README.md) | Y5 MOLDED (unmatched) |
| [B4 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d_b4](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d_b4/README.md) | Y2 PUCK (unmatched) |
| [B5 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d_b5](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d_b5/README.md) | Y7 W3011 (unmatched) |
| [B6 · Antenna](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [antenna](../../navigation/functional_block/communication/radio/antenna/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/antenna/sparkfun/README.md) / [spar_bb189d_b6](../../navigation/functional_block/communication/radio/antenna/sparkfun/spar_bb189d_b6/README.md) | Y6 W3062A (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d/README.md) | [J1 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B8 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d_b8](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d_b8/README.md) | [J2 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B9 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d_b9](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d_b9/README.md) | [J3 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B10 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d_b10](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d_b10/README.md) | [J4 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B11 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d_b11](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d_b11/README.md) | [J5 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
| [B12 · Coaxial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bb189d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [coaxial](../../navigation/functional_block/connector/coaxial/README.md) / [sparkfun](../../navigation/functional_block/connector/coaxial/sparkfun/README.md) / [spar_bb189d_b12](../../navigation/functional_block/connector/coaxial/sparkfun/spar_bb189d_b12/README.md) | [J6 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 through J6 feed Y7, Y2, Y3, Y4, Y5 and Y6 respectively. Only J4 reaches its antenna via R1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
