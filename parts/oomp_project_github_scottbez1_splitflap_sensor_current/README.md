# sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_scottbez1_splitflap_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_scottbez1_splitflap_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 3 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 3 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | MountingHole_Pad | MountingHoles:M4_mount | No supported OOMP component family could be inferred. |
| P100 | SENSOR | ModifiedSymbols:Pin_Header_Right_Angle_1x03 | No supported OOMP component family could be inferred. |
| U100 | AH3391Q | hall_effect:hall_effect_wide | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/scottbez1/splitflap)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_magnetic_hall_switch](../board_pattern_sensor_magnetic_hall_switch/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [AH3391Q sensor](oomp_normalized/presentation/modules/B1.svg) | [functional_block_sensor_magnetic_hall_switch](../functional_block_sensor_magnetic_hall_switch/README.md) | U100 |
| [Sensor port](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | P100 |
| [M4 mounting hole](oomp_normalized/presentation/modules/B3.svg) | [functional_block_physical_mounting](../functional_block_physical_mounting/README.md) | H1 |

**Legacy conversion notes**

- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 87b17c531c](https://github.com/scottbez1/splitflap/tree/87b17c531ca57b0bf10e86754e9d6b404b11a131) · [Source manifest](../../config/part_details/oomp_project_github_scottbez1_splitflap_sensor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [scottbez1/splitflap](https://github.com/scottbez1/splitflap). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.txt](../../config/part_details/oomp_project_github_scottbez1_splitflap_sensor_current/original/upstream/1-LICENSE.txt) · [2-README.md](../../config/part_details/oomp_project_github_scottbez1_splitflap_sensor_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The AH3391Q magnetic switch connects directly to a three-contact port.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 7 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The source uses automatic net names. Check pin numbering and external bias before use. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
