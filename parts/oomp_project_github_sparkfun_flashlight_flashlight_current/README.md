# Hardware/Flashlight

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

OOMP matched **4 of 8 eligible references (50.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT2 | BATTERY-20MM_PTH_KIT | BATTCOM_20MM_PTH_KIT | No supported OOMP component family could be inferred. |
| D1 | LED-5MM-KIT-NO-SILK | LED_5MM-KIT-NO-SILK | Component family was inferred, but package size was not. |
| R1 | 10 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S2 | SWITCH-SPDT-PTH-11.6X4.0MM-KIT | SWITCH_SPDT_PTH_11.6X4.0MM_KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Flashlight)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8aeb4f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_flashlight_flashlight_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0005](../board_pattern_lighting/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Flashlight modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0448/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0498/README.md) |

[Activity](#circuit-1) | [Coin cell](#circuit-2) | [Switch](#circuit-3)

<a name="circuit-1"></a>
### Activity · D1 · LED-5MM-KIT-NO-SILK

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8aeb4f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0690](../functional_block_indicator_activity/example/example_0690/README.md) | D1 LED-5MM-KIT-NO-SILK (unmatched) · R1 10 (unmatched) |

<a name="circuit-2"></a>
### Coin cell · BT2 · BATTERY-20MM_PTH_KIT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Coin cell · BT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8aeb4f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0030](../functional_block_battery_coin_cell/example/example_0030/README.md) | BT2 BATTERY-20MM_PTH_KIT (unmatched) |

<a name="circuit-3"></a>
### Switch · S2 · SWITCH-SPDT-PTH-11.6X4.0MM-KIT

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8aeb4f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0596](../functional_block_input_switch/example/example_0596/README.md) | S2 SWITCH-SPDT-PTH-11.6X4.0MM-KIT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 9 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
