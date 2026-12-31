# XG_Station_Power

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 10 eligible references (50.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| Hole | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 90nF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | 20P_Slot_Power | XG_Mobile:20P_Slot_Power | No supported OOMP component family could be inferred. |
| J2 | Conn_01x02 | XG_Mobile:2351970-1 | Component family was inferred, but package size was not. |
| J3 | 8730 | KEYSTONE_8730:KEYSTONE_8730 | No supported OOMP component family could be inferred. |
| SW1 | TL1260BQRBLK | TL1260_EWI | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/osy/XG_Mobile_Station)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1bc74f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [distribution](../../navigation/board_pattern/power/distribution/README.md) / [example_0003](../board_pattern_power_distribution/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="XG_Station_Power modules">](oomp_normalized/presentation/module_square.svg)

[Slot power connection](#circuit-1) | [Illuminated power switch](#circuit-2)

<a name="circuit-1"></a>
### Slot power connection · J1 · 20P_Slot_Power

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Slot power connection · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1bc74f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0058](../functional_block_connector_power/example/example_0058/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | J1 20P_Slot_Power (unmatched) · J2 Conn_01x02 (unmatched) · J3 8730 (unmatched) |

<a name="circuit-2"></a>
### Illuminated power switch · SW1 · TL1260BQRBLK

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Illuminated power switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1bc74f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0760](../functional_block_input_switch/example/example_0760/README.md) | SW1 TL1260BQRBLK (unmatched) · [R1 300](https://oom.lt/electronic_resistor_0603_300_ohm) · [R2 0R](https://oom.lt/electronic_resistor_0402_0_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R4 0R](https://oom.lt/electronic_resistor_0402_0_ohm) · C1 90nF (unmatched) |

### Circuit diagrams

[Slot power connection](oomp_normalized/presentation/modules/B1.svg) · [Illuminated power switch](oomp_normalized/presentation/modules/B2.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at e60648361e](https://github.com/osy/XG_Mobile_Station/tree/e60648361e3b87b0deefc6b327f89e04db2a7bb7) · [Source manifest](../../config/part_details/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [osy/XG_Mobile_Station](https://github.com/osy/XG_Mobile_Station). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.txt](../../config/part_details/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/original/upstream/1-LICENSE.txt) · [2-README.md](../../config/part_details/oomp_project_github_osy_xg_mobile_station_xg_station_power_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The slot adapter routes the power rail separately from an illuminated switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 39 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The button operates the control line. It does not directly interrupt the 20 V rail.
<!-- catalogue-blocks:end -->
