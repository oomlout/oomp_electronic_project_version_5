# sensors

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_sensors_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_sensors_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **3 of 12 eligible references (25.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF1, REF2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R1 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| R2 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| R3 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| R4 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| R5 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| R6 | R | Gboard:Registor | Component family was inferred, but package size was not. |
| U1 | ~ | Gboard:RPR220 | No supported OOMP component family could be inferred. |
| U2 | ~ | Gboard:RPR220 | No supported OOMP component family could be inferred. |
| U3 | ~ | Gboard:RPR220 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/google/mozc-devices)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9050d5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_google_mozc_devices_sensors_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [reflective](../../navigation/board_pattern/sensor/optical/reflective/README.md) / [example_0009](../board_pattern_sensor_optical_reflective/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="sensors modules">](oomp_normalized/presentation/module_square.svg)

[Dial sensor header](#circuit-1) | [RPR220 channel 1](#circuit-2) | [RPR220 channel 2](#circuit-3) | [RPR220 channel 3](#circuit-4)

<a name="circuit-1"></a>
### Dial sensor header · J1 · 5 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Dial sensor header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9050d5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0009](../functional_block_connector_header_power_data/example/example_0009/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 Conn_01x05_Pin](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-2"></a>
### RPR220 channel 1 · U1 · RPR220

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RPR220 channel 1 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9050d5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [example_0001](../functional_block_sensor_optical_reflective/example/example_0001/README.md) | U1 ~ (unmatched) · R1 R (unmatched) · R2 R (unmatched) |

<a name="circuit-3"></a>
### RPR220 channel 2 · U2 · RPR220

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RPR220 channel 2 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9050d5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [example_0001](../functional_block_sensor_optical_reflective/example/example_0001/README.md) | U2 ~ (unmatched) · R3 R (unmatched) · R4 R (unmatched) |

<a name="circuit-4"></a>
### RPR220 channel 3 · U3 · RPR220

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RPR220 channel 3 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9050d5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [reflective](../../navigation/functional_block/sensor/optical/reflective/README.md) / [example_0001](../functional_block_sensor_optical_reflective/example/example_0001/README.md) | U3 ~ (unmatched) · R5 R (unmatched) · R6 R (unmatched) |

### Circuit diagrams

[Dial sensor header](oomp_normalized/presentation/modules/B1.svg) · [RPR220 channel 1](oomp_normalized/presentation/modules/B2.svg) · [RPR220 channel 2](oomp_normalized/presentation/modules/B3.svg) · [RPR220 channel 3](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 1e93c1bc99](https://github.com/google/mozc-devices/tree/1e93c1bc9940063c4c4f65b5f211232dd4895f1b) · [Source manifest](../../config/part_details/oomp_project_github_google_mozc_devices_sensors_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 1 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [google/mozc-devices](https://github.com/google/mozc-devices). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_google_mozc_devices_sensors_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_google_mozc_devices_sensors_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_google_mozc_devices_sensors_current/original/upstream/3-README.md) · [4-README.md](../../config/part_details/oomp_project_github_google_mozc_devices_sensors_current/original/upstream/4-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three RPR220 symbols form separate optical channels. The header exposes their signals independently.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 29 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the resistance values before using the circuit. The input does not establish the dial decoding algorithm.
<!-- catalogue-blocks:end -->
