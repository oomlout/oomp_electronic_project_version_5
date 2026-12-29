# Hardware/SparkFun_Coin_Cell_Battery_Holder-24.5mm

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

OOMP matched **3 of 4 eligible references (75.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 6 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY245PTH | BATTCON_245MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Coin_Cell_Battery_Holder_Breakout-24.5mm)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a7c4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_coin_cell_battery_holder_breakout_24_5mm_spark_fun_coin_cell_battery_holder_24_5mm_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [battery](../../navigation/board_pattern/power/battery/README.md) / [holder](../../navigation/board_pattern/power/battery/holder/README.md) / [example_0009](../board_pattern_power_battery_holder/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Coin Cell Battery Holder 24.5mm modules">](oomp_normalized/presentation/module_square.svg)

**Still to verify** · Check 12.5mm board legend against 24.5mm title and BATTCON_245MM_PTH package.

[Coin cell](#circuit-1) | [Power header](#circuit-2)

<a name="circuit-1"></a>
### Coin cell · BAT1 · BATTERY245PTH

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a7c4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0032](../functional_block_battery_coin_cell/example/example_0032/README.md) | BAT1 BATTERY245PTH (unmatched) |

<a name="circuit-2"></a>
### Power header · J3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a7c4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2350](../functional_block_connector_header/example/example_2350/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BAT1.3 positive goes to J3.2. BAT1.2 returns to J3.1. BAT1.1 has no assigned net. Outer land centres are 25.4 mm apart.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 4 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check 12.5mm board legend against 24.5mm title and BATTCON_245MM_PTH package.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 2 | B1, B2 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
