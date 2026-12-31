# KF141R quick-connect 1 REV0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_wago_kf141r_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_wago_kf141r_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 2 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 2 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x10 | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | Conn_01x10 | dp_connector:wago_kf141r_2.54 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/BusPirate5-hardware)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=483e45) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_wago_kf141r_adapter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [terminal](../../navigation/board_pattern/adapter/terminal/README.md) / [example_0003](../board_pattern_adapter_terminal/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="KF141R quick-connect 1 REV0 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Connector standard](../connector_standard/README.md) | [Bus Pirate 10-pin](../connector_standard_expansion_bus_pirate/example/example_0003/README.md) |

[Host socket](#circuit-1) | [KF141R terminal](#circuit-2)

<a name="circuit-1"></a>
### Host socket · J1 · 10 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Host socket · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=483e45&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3056](../functional_block_connector_header/example/example_3056/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J1 Conn_01x10 (unmatched) |

<a name="circuit-2"></a>
### KF141R terminal · J2 · Conn_01x10

| Circuit and taxonomy | Components |
|---|---|
| [B2 · KF141R terminal · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=483e45&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal_block](../../navigation/functional_block/connector/terminal_block/README.md) / [example_0001](../functional_block_connector_terminal_block/example/example_0001/README.md) | J2 Conn_01x10 (unmatched) |

### Circuit diagrams

[Host socket](oomp_normalized/presentation/modules/B1.svg) · [KF141R terminal](oomp_normalized/presentation/modules/B2.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Bus Pirate 10-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_bus_pirate.svg)

[Source at acb9cd667c](https://github.com/DangerousPrototypes/BusPirate5-hardware/tree/acb9cd667ce608e7eb560a663938787343b424c4) · [Source manifest](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_wago_kf141r_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [DangerousPrototypes/BusPirate5-hardware](https://github.com/DangerousPrototypes/BusPirate5-hardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.TXT](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_wago_kf141r_adapter_current/original/upstream/1-LICENSE.TXT)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Ten distinct nets connect a single-row host socket to the KF141R terminal block. The source does not assign signal functions.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 20 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check connector orientation, voltage levels and fitted options before reuse.
<!-- catalogue-blocks:end -->
