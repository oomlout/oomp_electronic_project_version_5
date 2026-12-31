# sensorboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| P1 | CONN_01X04 | footprint:0855025005 | No supported OOMP component family could be inferred. |
| REF** | MountingHole_2.7mm_M2.5_Pad | Mounting_Holes:MountingHole_2.7mm_M2.5_Pad | Component family was inferred, but package size was not. |
| U1 | LP38691 | Housings_DFN_QFN:DFN-6-1EP_3x3mm_Pitch0.95mm | No supported OOMP component family could be inferred. |
| U2 | MCP9808 | Housings_DFN_QFN:DFN-8-1EP_3x2mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U3 | ABPMANN030PG2A3 | footprint:ABPMANN030PG2A3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jeffkub/beer-gauge)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_environmental_multi_parameter](../board_pattern_sensor_environmental_multi_parameter/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [I2C and power](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_i2c_header](../functional_block_connector_i2c_header/README.md) | P1, R1, R2 |
| [LP38691 regulator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_supply_regulator](../functional_block_power_supply_regulator/README.md) | U1, C1, C2 |
| [MCP9808 temperature](oomp_normalized/presentation/modules/B3.svg) | [functional_block_sensor_temperature](../functional_block_sensor_temperature/README.md) | U2, C3, R3 |
| [ABP pressure sensor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_sensor_pressure](../functional_block_sensor_pressure/README.md) | U3, C4, R4 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at ec4dd06c50](https://github.com/jeffkub/beer-gauge/tree/ec4dd06c508aca71930bf60e22829dfb8133f0ac) · [Source manifest](../../config/part_details/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 6 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [jeffkub/beer-gauge](https://github.com/jeffkub/beer-gauge). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_jeffkub_beer_gauge_sensorboard_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

This I2C board combines temperature and pressure sensing on a regulated 3.3 V rail.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 42 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm external I2C pull-ups and sensor addresses. Bypass assignment is based on the shared rail. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
