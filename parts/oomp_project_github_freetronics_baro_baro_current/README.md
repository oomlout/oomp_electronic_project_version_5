# Baro

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_baro_baro_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_baro_baro_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_3_microchip_mcp1700t_3302e_tt) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | MS563702BA03 | MS5637 | No supported OOMP component family could be inferred. |
| Q1 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |
| Q2 | RJU003N03 N-MOSFET | SOT32-3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/BARO)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_environmental_atmospheric_pressure](../board_pattern_sensor_environmental_atmospheric_pressure/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Bus pull-ups](oomp_normalized/presentation/modules/B1.svg) | [functional_block_communication_i2c_pullups](../functional_block_communication_i2c_pullups/README.md) | R3, R4 |
| [MCP1700T-3302E/TT](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_supply_linear_regulator_mcp1700](../functional_block_power_supply_linear_regulator_mcp1700/README.md) | IC1 |
| [MS563702BA03](oomp_normalized/presentation/modules/B3.svg) | [functional_block_sensor_environmental_ms563702](../functional_block_sensor_environmental_ms563702/README.md) | IC2 |
| [Capacitor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C2 |
| [Resistor](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R1 |
| [Resistor](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R2 |
| [Transistor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) | Q1 |
| [Transistor](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) | Q2 |
| [Strap](oomp_normalized/presentation/modules/B10.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) | SJ1 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H1 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H3 |
| [Header](oomp_normalized/presentation/modules/B13.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H2 |
| [Header](oomp_normalized/presentation/modules/B14.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | H4 |

[Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

[Source at 7b67e62409](https://github.com/freetronics/BARO/tree/7b67e6240948132382d36eae154f31cbd58f1474) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_baro_baro_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [freetronics/BARO](https://github.com/freetronics/BARO). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.



Hardware notice · [TAPR-OHL](../../config/part_details/oomp_project_github_freetronics_baro_baro_current/original/working.sch#L1180) · Design text. Local review only. Confirm attribution, version, changes and notification terms before distribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including MS563702BA03. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
