# gas_sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 11 eligible references (9.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | MQ-135 | Sensor:MQ-6 | No supported OOMP component family could be inferred. |
| C1 | 100nF | Capacitor_THT:C_Disc_D7.0mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| J1 | Conn_01x04 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| R1 | 4,7k | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R2 | 220 | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| R3 | 220 | Resistor_THT:R_Box_L13.0mm_W4.0mm_P9.00mm | Component family was inferred, but package size was not. |
| RV1 | R_POT | 3362P-1-103:TRIM_3362P-1-103 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LM393 | Package_DIP:DIP-8_W7.62mm | LM393 value alone cannot override a package incompatible with SOIC-8. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/BeeHive-org/BeeHive)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_environmental_air_quality](../board_pattern_sensor_environmental_air_quality/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [MQ-135 sensing element](oomp_normalized/presentation/modules/B1.svg) | [functional_block_sensor_gas](../functional_block_sensor_gas/README.md) | A1, R1 |
| [LM393 threshold detector](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_comparator](../functional_block_analog_comparator/README.md) | U1, RV1, C1 |
| [Threshold LED](oomp_normalized/presentation/modules/B3.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D1, R2 |
| [Power indicator](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_status_power](../functional_block_indicator_status_power/README.md) | D2, R3 |
| [Four-pin header](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | J1 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at a7bbd36c15](https://github.com/BeeHive-org/BeeHive/tree/a7bbd36c15c2fb293a4699d9088aaf81921192e2) · [Source manifest](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 10 footprints remain unmatched.

Original design from [BeeHive-org/BeeHive](https://github.com/BeeHive-org/BeeHive). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_bee_hive_org_bee_hive_gas_sensor_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A separate comparator provides a digital threshold output alongside the sensor signal.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 33 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The source draws one comparator and the power unit of the LM393. Check the remaining inputs. No gas calibration was performed. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
