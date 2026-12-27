# Super Lucky Multi FPC

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fpc_smt_adapter_pcbs_super_lucky_multi_fpc_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fpc_smt_adapter_pcbs_super_lucky_multi_fpc_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **2 of 8 eligible references (25.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 9 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CON1 | PINHD-1X40-0.5MM | 1X40-0.5MM | PCB pad count or mounting type conflicts with the inferred part. |
| JP1 | PINHD-2X20-BIG | 2X20-BIG | No supported OOMP component family could be inferred. |
| U$1 | PINHD-1X40-0.6MM | 1X40-0.6MM | PCB pad count or mounting type conflicts with the inferred part. |
| U$2 | PINHD-1X40-0.7MM | 1X40-0.7MM | PCB pad count or mounting type conflicts with the inferred part. |
| U$3 | PINHD-1X40-0.8MM | 1X40-0.8MM | PCB pad count or mounting type conflicts with the inferred part. |
| U$4 | PINHD-1X40-1MM | 1X40-1MM | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **299 DRC violations** (62 errors and 237 warnings) and **0 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-FPC-SMT-Adapter-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fpc_smt_adapter_pcbs_super_lucky_multi_fpc_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [adafruit](../../navigation/board_pattern/passive_adapter/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Super Lucky Multi FPC modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_1c57ab](../../navigation/functional_block/connector/fpc/adafruit/adaf_1c57ab/README.md) | CON1 PINHD-1X40-0.5MM (unmatched) |
| [B2 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_1c57ab_b2](../../navigation/functional_block/connector/fpc/adafruit/adaf_1c57ab_b2/README.md) | U$1 PINHD-1X40-0.6MM (unmatched) |
| [B3 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_1c57ab_b3](../../navigation/functional_block/connector/fpc/adafruit/adaf_1c57ab_b3/README.md) | U$2 PINHD-1X40-0.7MM (unmatched) |
| [B4 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_1c57ab_b4](../../navigation/functional_block/connector/fpc/adafruit/adaf_1c57ab_b4/README.md) | U$3 PINHD-1X40-0.8MM (unmatched) |
| [B5 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [adafruit](../../navigation/functional_block/connector/fpc/adafruit/README.md) / [adaf_1c57ab_b5](../../navigation/functional_block/connector/fpc/adafruit/adaf_1c57ab_b5/README.md) | U$4 PINHD-1X40-1MM (unmatched) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_1c57ab](../../navigation/functional_block/connector/header/adafruit/adaf_1c57ab/README.md) | [JP2 PINHD-1X20-BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_1c57ab_b7](../../navigation/functional_block/connector/header/adafruit/adaf_1c57ab_b7/README.md) | [JP3 PINHD-1X20-BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c57ab&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_1c57ab_b8](../../navigation/functional_block/connector/header/adafruit/adaf_1c57ab_b8/README.md) | JP1 PINHD-2X20-BIG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 280 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
