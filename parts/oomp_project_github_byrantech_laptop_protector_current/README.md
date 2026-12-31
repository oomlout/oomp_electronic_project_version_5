# protector

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_byrantech_laptop_protector_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_byrantech_laptop_protector_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 6 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | CSD16301Q2 | Package_SON:Texas_DQK | Component family was inferred, but package size was not. |
| Q2 | CSD16301Q2 | Package_SON:Texas_DQK | Component family was inferred, but package size was not. |
| U1 | BQ29707 | Package_SON:WSON-6_1.5x1.5mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/byrantech/laptop)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf72fb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_byrantech_laptop_protector_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [example_0004](../board_pattern_power_battery/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="protector modules">](oomp_normalized/presentation/module_square.svg)

[BQ29707 cell protection](#circuit-1) | [Cell terminals](#circuit-2) | [Output terminals](#circuit-3)

<a name="circuit-1"></a>
### BQ29707 cell protection · U1 · BQ29707

| Circuit and taxonomy | Components |
|---|---|
| [B1 · BQ29707 cell protection · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf72fb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [protection](../../navigation/functional_block/power_supply/protection/README.md) / [example_0001](../functional_block_power_supply_protection/example/example_0001/README.md) | U1 BQ29707 (unmatched) · Q1 CSD16301Q2 (unmatched) · Q2 CSD16301Q2 (unmatched) · [R1 330R](https://oom.lt/electronic_resistor_0402_330_ohm) · [R2 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Cell terminals · TP2 · CELL_P

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Cell terminals · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf72fb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0041](../functional_block_connector_power/example/example_0041/README.md) | TP2 CELL_P (unmatched) · TP3 CELL_N (unmatched) |

<a name="circuit-3"></a>
### Output terminals · TP1 · OUT_P

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Output terminals · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bf72fb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0042](../functional_block_connector_power/example/example_0042/README.md) | TP1 OUT_P (unmatched) · TP4 OUT_N (unmatched) |

### Circuit diagrams

[BQ29707 cell protection](oomp_normalized/presentation/modules/B1.svg) · [Cell terminals](oomp_normalized/presentation/modules/B2.svg) · [Output terminals](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 007e853d2f](https://github.com/byrantech/laptop/tree/007e853d2f83b203596a4d7961429e91b77840d3) · [Source manifest](../../config/part_details/oomp_project_github_byrantech_laptop_protector_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 3 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [byrantech/laptop](https://github.com/byrantech/laptop). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_byrantech_laptop_protector_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_byrantech_laptop_protector_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_byrantech_laptop_protector_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A cell monitor drives two series MOSFETs on the negative lead. Cell and output share the positive rail.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The labels identify the intended terminals. Thresholds and operation have not been tested.
<!-- catalogue-blocks:end -->
