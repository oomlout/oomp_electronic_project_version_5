# Breadboard Power Supply

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 17 eligible references (23.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J3, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10u | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C2 | 1u | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| C3 | 0.1u | Capacitor_THT:C_Disc_D3.0mm_W1.6mm_P2.50mm | Component family was inferred, but package size was not. |
| D1 | LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| J1 | Barrel_Jack_Switch | Connector_BarrelJack:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| J2 | Screw_Terminal_01x02 | TerminalBlock:TerminalBlock_bornier-2_P5.08mm | No supported OOMP component family could be inferred. |
| J5 | Screw_Terminal_01x02 | TerminalBlock:TerminalBlock_bornier-2_P5.08mm | No supported OOMP component family could be inferred. |
| R1 | 560 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R2 | 330 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| R3 | 560 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| S1 | EG1218 | digikey-footprints:Switch_Slide_11.6x4mm_EG1218 | No supported OOMP component family could be inferred. |
| U1 | LM317_TO-220 | Package_TO_SOT_THT:TO-220-3_Vertical | No supported OOMP component family could be inferred. |
| U2 | LM7805_TO220 | Package_TO_SOT_THT:TO-220-3_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/futureshocked/KLP4e_Breadboard-Power-Supply)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [linear](../../navigation/board_pattern/power/converter/linear/README.md) / [example_0005](../board_pattern_power_converter_linear/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Breadboard Power Supply modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0833/README.md) |

[Switched barrel input](#circuit-1) | [Adjustable 3.3 V stage](#circuit-2) | [Fixed 5 V stage](#circuit-3) | [Upper output selection](#circuit-4) | [Lower output selection](#circuit-5)

<a name="circuit-1"></a>
### Switched barrel input · J1 · Barrel_Jack_Switch

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switched barrel input · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0048](../functional_block_connector_power/example/example_0048/README.md) | J1 Barrel_Jack_Switch (unmatched) · S1 EG1218 (unmatched) · C1 10u (unmatched) · D1 LED (unmatched) · R1 560 (unmatched) |

<a name="circuit-2"></a>
### Adjustable 3.3 V stage · U1 · LM317_TO-220

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Adjustable 3.3 V stage · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0138](../functional_block_power_supply_linear_regulator/example/example_0138/README.md) | U1 LM317_TO-220 (unmatched) · R2 330 (unmatched) · R3 560 (unmatched) · C2 1u (unmatched) |

<a name="circuit-3"></a>
### Fixed 5 V stage · U2 · LM7805_TO220

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Fixed 5 V stage · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0139](../functional_block_power_supply_linear_regulator/example/example_0139/README.md) | U2 LM7805_TO220 (unmatched) · C3 0.1u (unmatched) |

<a name="circuit-4"></a>
### Upper output selection · J3 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Upper output selection · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0049](../functional_block_connector_power/example/example_0049/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J3 Conn_01x03_Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) · J2 Screw_Terminal_01x02 (unmatched) · [J4 Conn_01x02_Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-5"></a>
### Lower output selection · J7 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Lower output selection · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=26c918&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0049](../functional_block_connector_power/example/example_0049/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J7 Conn_01x03_Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) · J5 Screw_Terminal_01x02 (unmatched) · [J6 Conn_01x02_Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Circuit diagrams

[Switched barrel input](oomp_normalized/presentation/modules/B1.svg) · [Adjustable 3.3 V stage](oomp_normalized/presentation/modules/B2.svg) · [Fixed 5 V stage](oomp_normalized/presentation/modules/B3.svg) · [Upper output selection](oomp_normalized/presentation/modules/B4.svg) · [Lower output selection](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

[Source at be0db6eda9](https://github.com/futureshocked/KLP4e_Breadboard-Power-Supply/tree/be0db6eda915053b582fe7388485e4bfa8ca8d0d) · [Source manifest](../../config/part_details/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 13 footprints remain unmatched.

Original design from [futureshocked/KLP4e_Breadboard-Power-Supply](https://github.com/futureshocked/KLP4e_Breadboard-Power-Supply). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_futureshocked_klp4e_breadboard_power_supply_breadboard_power_supply_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two linear regulators feed independently selectable upper and lower breadboard rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm jumper settings and feedback values against the intended voltage. Rail labels are source names, not measured outputs.
<!-- catalogue-blocks:end -->
