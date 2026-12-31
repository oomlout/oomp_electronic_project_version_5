# BME680-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| HOUSING0 | 1 | [`mechanical_mounting_hole_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | BREAKOUT-20X20 | BREAKOUT-20X20 | No supported OOMP component family could be inferred. |
| IC1 | BME680 | BME680 | No supported OOMP component family could be inferred. |
| IC2 | LDO-TS9011-3V3 | SOT23 | No supported OOMP component family could be inferred. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T2 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/BME680-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0019](../board_pattern_sensor_environmental_multi_parameter/example/example_0019/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="BME680-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0946/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0840/README.md) |

[BME680 sensing](#circuit-1) | [TS9011 supply](#circuit-2) | [BSS138PS translators](#circuit-3) | [Host connection](#circuit-4)

<a name="circuit-1"></a>
### BME680 sensing · IC1 · BME680

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · BME680 sensing · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [example_0005](../functional_block_sensor_environmental/example/example_0005/README.md)<br>↳ Local bypass · C1 100n · VCC to GND<br>↳ Local bypass · C2 100n · VCC to GND | IC1 BME680 (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · J1 JUMPER2-0603 (unmatched) |

<a name="circuit-2"></a>
### TS9011 supply · IC2 · LDO-TS9011-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TS9011 supply · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0149](../functional_block_power_supply_linear_regulator/example/example_0149/README.md) | IC2 LDO-TS9011-3V3 (unmatched) · [C3 2u2](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) · [C4 2u2](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-3"></a>
### BSS138PS translators · T1 · BSS138PS

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · BSS138PS translators · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0009](../functional_block_level_translation_mosfet/example/example_0009/README.md) | T1 BSS138PS (unmatched) · T2 BSS138PS (unmatched) · [R1 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R2 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R3 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R5 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R6 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R7 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R8 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-4"></a>
### Host connection · B1 · 7 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Host connection · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0049](../functional_block_connector_header_power_data/example/example_0049/README.md)<br>B1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | B1 BREAKOUT-20X20 (unmatched) |

### Circuit diagrams

[BME680 sensing](oomp_normalized/presentation/modules/B1.svg) · [TS9011 supply](oomp_normalized/presentation/modules/B2.svg) · [BSS138PS translators](oomp_normalized/presentation/modules/B3.svg) · [Host connection](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

[Source at b244f4da22](https://github.com/watterott/BME680-Breakout/tree/b244f4da22ee88cbd64ec7900c7e0dfea2460fbb) · [Source manifest](../../config/part_details/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 12 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [watterott/BME680-Breakout](https://github.com/watterott/BME680-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The BME680 module uses a local 3.3 V supply and translates four bus signals between the host and sensor rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the state of J1 and selected bus mode before connecting the board.
<!-- catalogue-blocks:end -->
