# BreadBoard-Power-Supply_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 30 eligible references (53.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | DIODE-SOD80 | SOD80 | Component family was inferred, but package size was not. |
| D2 | DIODE-SOD80 | SOD80 | Component family was inferred, but package size was not. |
| IC1 | VREG-TS1117CW-5V | SOT223 | No supported OOMP component family could be inferred. |
| IC2 | VREG-TS1117CW-3V3 | SOT223 | No supported OOMP component family could be inferred. |
| J1 | DC-JACK-2.1 | DC-JACK | No supported OOMP component family could be inferred. |
| J2 | USB-AB-MICROB-2 | USB-MICROB-10118194 | No supported OOMP component family could be inferred. |
| J3 | MA02-1 | MA02-1 | No supported OOMP component family could be inferred. |
| J4 | MA02-1 | MA02-1 | No supported OOMP component family could be inferred. |
| J5 | MA02-1 | MA02-1 | No supported OOMP component family could be inferred. |
| J6 | MA02-1 | MA02-1 | No supported OOMP component family could be inferred. |
| JP1 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| JP2 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| POWER0 | SW-2UMGF1260159 | GF1260159 | No supported OOMP component family could be inferred. |
| T1 | MOSFET-P-SOT23 | SOT23 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/Breadboard-Power-Supply)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [linear](../../navigation/board_pattern/power/converter/linear/README.md) / [example_0008](../board_pattern_power_converter_linear/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="BreadBoard-Power-Supply_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0852/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0951/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0589/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0642/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0839/README.md) |

[Jack and USB selection](#circuit-1) | [5 V regulator](#circuit-2) | [3.3 V regulator](#circuit-3) | [Rail indication](#circuit-4) | [Breadboard rails](#circuit-5)

<a name="circuit-1"></a>
### Jack and USB selection · J1 · DC-JACK-2.1

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Jack and USB selection · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0042](../functional_block_power_supply_input_switch/example/example_0042/README.md) | J1 DC-JACK-2.1 (unmatched) · J2 USB-AB-MICROB-2 (unmatched) · [F1 FUSE-0805](https://oom.lt/electronic_fuse_0805_resettable) · D1 DIODE-SOD80 (unmatched) · D2 DIODE-SOD80 (unmatched) · T1 MOSFET-P-SOT23 (unmatched) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R5 0](https://oom.lt/electronic_resistor_0402_0_ohm) · POWER0 SW-2UMGF1260159 (unmatched) |

<a name="circuit-2"></a>
### 5 V regulator · IC1 · VREG-TS1117CW-5V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 5 V regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0150](../functional_block_power_supply_linear_regulator/example/example_0150/README.md)<br>↳ Input bypass · C1 4u7/25V · VIN to GND<br>↳ Input bypass · C3 100n · VIN to GND<br>↳ Output bypass · C6 100n · +5V to GND<br>↳ Output bypass · C7 4u7 · +5V to GND | IC1 VREG-TS1117CW-5V (unmatched) · [C1 4u7/25V](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-3"></a>
### 3.3 V regulator · IC2 · VREG-TS1117CW-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 3.3 V regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0151](../functional_block_power_supply_linear_regulator/example/example_0151/README.md)<br>↳ Input bypass · C2 4u7/25V · VIN to GND<br>↳ Input bypass · C4 100n · VIN to GND<br>↳ Output bypass · C5 100n · +3V3 to GND<br>↳ Output bypass · C8 4u7 · +3V3 to GND | IC2 VREG-TS1117CW-3V3 (unmatched) · [C2 4u7/25V](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C8 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-4"></a>
### Rail indication · D3 · LED-0603

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail indication · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0392](../functional_block_indicator_status_power/example/example_0392/README.md) | [D3 LED-0603](https://oom.lt/electronic_led_0603) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [D4 LED-0603](https://oom.lt/electronic_led_0603) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-5"></a>
### Breadboard rails · JP1 · 3 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Breadboard rails · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power](../../navigation/functional_block/connector/header/power/README.md) / [example_0005](../functional_block_connector_header_power/example/example_0005/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP1 MA03-1 (unmatched) · JP2 MA03-1 (unmatched) · J3 MA02-1 (unmatched) · J4 MA02-1 (unmatched) · J5 MA02-1 (unmatched) · J6 MA02-1 (unmatched) |

### Circuit diagrams

[Jack and USB selection](oomp_normalized/presentation/modules/B1.svg) · [5 V regulator](oomp_normalized/presentation/modules/B2.svg) · [3.3 V regulator](oomp_normalized/presentation/modules/B3.svg) · [Rail indication](oomp_normalized/presentation/modules/B4.svg) · [Breadboard rails](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Input bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_input_bypass_capacitor.svg) · [Output bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_output_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

[Source at 9bf2ad40cb](https://github.com/watterott/Breadboard-Power-Supply/tree/9bf2ad40cb8f68afdb0eaab84b31b7382fc57361) · [Source manifest](../../config/part_details/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 16 placements, 0 missing models and 0 placements to review. 14 footprints remain unmatched.

Original design from [watterott/Breadboard-Power-Supply](https://github.com/watterott/Breadboard-Power-Supply). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A switched input feeds two TS1117 regulators and two independently selected breadboard outputs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 83 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check selector positions and actual jumper population before powering the breadboard.
<!-- catalogue-blocks:end -->
