# sensorboard_DPS310

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 11 eligible references (45.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x01 | pad:edge_pin | Component family was inferred, but package size was not. |
| J2 | Conn_01x01 | pad:edge_pin | Component family was inferred, but package size was not. |
| J3 | Conn_01x01 | pad:edge_pin | Component family was inferred, but package size was not. |
| J4 | Conn_01x01 | pad:edge_pin | Component family was inferred, but package size was not. |
| J5 | Conn_01x01 | pad:edge_pin | Component family was inferred, but package size was not. |
| U2 | DPS310 | Package_LGA:Bosch_LGA-8_2x2.5mm_P0.65mm_ClockwisePinNumbering | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/asterics/FLipMouse)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_environmental_atmospheric_pressure](../board_pattern_sensor_environmental_atmospheric_pressure/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Bus pull-ups](oomp_normalized/presentation/modules/B1.svg) | [functional_block_communication_i2c_pullups](../functional_block_communication_i2c_pullups/README.md) | R1, R2 |
| [DPS310](oomp_normalized/presentation/modules/B2.svg) | [functional_block_sensor_environmental_dps310](../functional_block_sensor_environmental_dps310/README.md) | U2, C2, C3, C1 |
| [Contact](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J1 |
| [Contact](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J2 |
| [Contact](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J3 |
| [Contact](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J4 |
| [Contact](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J5 |
| [Contact](oomp_normalized/presentation/modules/B8.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) | TP1 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at c203799654](https://github.com/asterics/FLipMouse/tree/c203799654618bcb83c3f494659c512ccf8068e1) · [Source manifest](../../config/part_details/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [asterics/FLipMouse](https://github.com/asterics/FLipMouse). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/original/upstream/2-README.md)

Hardware notice · [CC-BY-SA-4.0](../../config/part_details/oomp_project_github_asterics_flip_mouse_sensorboard_dps310_current/original/upstream/1-LICENSE#L7) · Hardware and documentation. GPL applies to software.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including DPS310. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 24 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
