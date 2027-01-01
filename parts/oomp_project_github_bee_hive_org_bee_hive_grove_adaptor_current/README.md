# grove_adaptor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 2 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 4 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x04 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x04 | Grove-Gas Sensor v1.4:4P-LEADED-2.0 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/BeeHive-org/BeeHive)


<!-- square:start -->
## Inside the board

[board_pattern_adapter](../board_pattern_adapter/README.md) / [Example 83](../board_pattern_adapter/example/example_0083/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Header](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3504](../functional_block_connector_header/example/example_3504/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3504](../functional_block_connector_header/example/example_3504/README.md) | J2 |

**Legacy conversion notes**

- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at a7bbd36c15](https://github.com/BeeHive-org/BeeHive/tree/a7bbd36c15c2fb293a4699d9088aaf81921192e2) · [Source manifest](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [BeeHive-org/BeeHive](https://github.com/BeeHive-org/BeeHive). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_grove_adaptor_current/original/upstream/3-README.md)

The upstream notices include possible use restrictions. Check the terms for the hardware before redistribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including 4 shared nets across connector-only terminals. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 8 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
