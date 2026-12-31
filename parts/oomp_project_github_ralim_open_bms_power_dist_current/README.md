# Power Dist

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ralim_open_bms_power_dist_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ralim_open_bms_power_dist_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **4 of 14 eligible references (28.6%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| MK1, MK2, MK5, MK6 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J101 | CONN_01X02 | XTConnectors:XT30PW_Female | Component family was inferred, but package size was not. |
| J102 | CONN_01X02 | XTConnectors:XT30PW_Male | Component family was inferred, but package size was not. |
| J103 | CONN_01X02 | XTConnectors:XT30PW_Male | Component family was inferred, but package size was not. |
| J104 | CONN_01X02 | XTConnectors:XT30PW_Male | Component family was inferred, but package size was not. |
| J105 | CONN_01X04 | Connectors_JST:JST_XH_S04B-XH-A_04x2.50mm_Angled | Component family was inferred, but package size was not. |
| J106 | CONN_01X04 | Connectors_JST:JST_XH_S04B-XH-A_04x2.50mm_Angled | Component family was inferred, but package size was not. |
| J107 | CONN_01X04 | Connectors_JST:JST_XH_S04B-XH-A_04x2.50mm_Angled | Component family was inferred, but package size was not. |
| J108 | CONN_01X04 | Connectors_JST:JST_XH_S04B-XH-A_04x2.50mm_Angled | Component family was inferred, but package size was not. |
| J109 | CONN_01X02 | XTConnectors:XT30 | Component family was inferred, but package size was not. |
| J110 | CONN_01X04 | Connectors_JST:JST_XH_B04B-XH-A_04x2.50mm_Straight | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Ralim/Open-BMS)


<!-- square:start -->
## Inside the board

[board_pattern_power_distribution](../board_pattern_power_distribution/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Two-pin power taps](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | J101, J102, J103, J104, J109 |
| [Four-pin power taps](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | J105, J106, J107, J108, J110 |

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 0b4dc80f8b](https://github.com/Ralim/Open-BMS/tree/0b4dc80f8bb9b302abc8adb197ef20ba944d12d1) · [Source manifest](../../config/part_details/oomp_project_github_ralim_open_bms_power_dist_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 10 footprints remain unmatched.

Original design from [Ralim/Open-BMS](https://github.com/Ralim/Open-BMS). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_ralim_open_bms_power_dist_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_ralim_open_bms_power_dist_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Five two-pin and five four-pin connectors distribute common rails without active conversion.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 30 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the external source and connector polarity. The board provides no regulation for 1S or 2S. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
