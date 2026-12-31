# ACS72X-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 7 eligible references (28.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2A0 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2B0 | nb | C0603 | The component value could not be normalized into an OOMP ID. |
| IC1 | ACS724LLCTR | SO8 | No supported OOMP component family could be inferred. |
| J1 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| P+0 | WIREPADSMD5-2,5 | 5-2,5 | No supported OOMP component family could be inferred. |
| P-0 | WIREPADSMD5-2,5 | 5-2,5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/ACS72X-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8c83) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0020](../board_pattern_sensor_current/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ACS72X-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0940/README.md) |

[ACS724 sensor](#circuit-1) | [Current path](#circuit-2) | [Measurement output](#circuit-3)

<a name="circuit-1"></a>
### ACS724 sensor · IC1 · ACS724LLCTR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ACS724 sensor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8c83&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [example_0004](../functional_block_sensor_current/example/example_0004/README.md)<br>↳ Local bypass · C1 100n · VCC to GND | IC1 ACS724LLCTR (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2A0 1n](https://oom.lt/electronic_capacitor_0402_1_nano_farad) · C2B0 nb (unmatched) |

<a name="circuit-2"></a>
### Current path · P+0 · WIREPADSMD5-2,5

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current path · P+0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8c83&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0267](../functional_block_connector_terminal/example/example_0267/README.md) | P+0 WIREPADSMD5-2,5 (unmatched) · P-0 WIREPADSMD5-2,5 (unmatched) |

<a name="circuit-3"></a>
### Measurement output · J1 · 3 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Measurement output · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d8c83&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0051](../functional_block_connector_header_power_data/example/example_0051/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J1 MA03-1 (unmatched) |

### Circuit diagrams

[ACS724 sensor](oomp_normalized/presentation/modules/B1.svg) · [Current path](oomp_normalized/presentation/modules/B2.svg) · [Measurement output](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

[Source at 24d2077f06](https://github.com/watterott/ACS72X-Breakout/tree/24d2077f0662e291db3d725c7b8904a7de4526c6) · [Source manifest](../../config/part_details/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [watterott/ACS72X-Breakout](https://github.com/watterott/ACS72X-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_acs72_x_breakout_acs72_x_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The ACS724 exposes its analogue current signal at a separate three-pin connector.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 19 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the installed range and filter population. C2B is marked nb. The Eagle schematic omits the Nets layer declaration. A temporary import restores that declaration and checks all six exported net groups against the original PCB.
<!-- catalogue-blocks:end -->
