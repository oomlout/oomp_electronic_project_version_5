# Switch-N-Sense

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 36 eligible references (50.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R13 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R12 | 2 | [`electronic_resistor_0603_4_7_ohm`](https://oom.lt/electronic_resistor_0603_4_7_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15, R16 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RT1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SMCJ24A | LibreSolar:D_SMC | Component family was inferred, but package size was not. |
| D2 | SMCJ24A | LibreSolar:D_SMC | Component family was inferred, but package size was not. |
| P2 | CONN_01X01 | LibreSolar:Wuerth_WP-THRBU | No supported OOMP component family could be inferred. |
| P3 | CONN_01X01 | LibreSolar:Wuerth_WP-THRBU | No supported OOMP component family could be inferred. |
| P4 | CONN_01X01 | LibreSolar:Wuerth_WP-THRBU | No supported OOMP component family could be inferred. |
| P5 | CONN_01X01 | LibreSolar:Wuerth_WP-THRBU | No supported OOMP component family could be inferred. |
| P6 | Conn_Switch-N-Sense | LibreSolar:Wuerth_WR-FPC_686112148922 | No supported OOMP component family could be inferred. |
| Q1 | BSC014N04LS | LibreSolar:5X6_MOSFET | Component family was inferred, but package size was not. |
| Q2 | BSC014N04LS | LibreSolar:5X6_MOSFET | Component family was inferred, but package size was not. |
| Q3 | BSC014N04LS | LibreSolar:5X6_MOSFET | Component family was inferred, but package size was not. |
| Q4 | BSC014N04LS | LibreSolar:5X6_MOSFET | Component family was inferred, but package size was not. |
| Q5 | ZXMP6A13F | LibreSolar:SOT-23 | Component family was inferred, but package size was not. |
| R1 | 2m | LibreSolar:R_Bourns_CRE2512 | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 2m | LibreSolar:R_Bourns_CRE2512 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 330 | LibreSolar:R_2010_5025 | Component family was inferred, but package size was not. |
| R6 | 330 | LibreSolar:R_2010_5025 | Component family was inferred, but package size was not. |
| R7 | 330 | LibreSolar:R_2010_5025 | Component family was inferred, but package size was not. |
| U1 | BQ76200 | Package_SO:TSSOP-16_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/LibreSolar/bms-5s50-sc)


<!-- square:start -->
## Inside the board

[board_pattern_power_battery](../board_pattern_power_battery/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [BQ76200 gate driver](oomp_normalized/presentation/modules/B1.svg) | [functional_block_power_supply_battery](../functional_block_power_supply_battery/README.md) | U1, C1, C2, C5, R8, R9, R12, R13 |
| [Charge and discharge switches](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_switch_mosfet](../functional_block_power_switch_mosfet/README.md) | Q1, Q2, Q3, Q4, R10, R11 |
| [Precharge path](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_switch_mosfet](../functional_block_power_switch_mosfet/README.md) | Q5, R5, R6, R7 |
| [Battery and load terminals](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | P2, P3, P4, P5, D1, D2, C3, C4, C6, C7 |
| [Return shunts](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_current_sense](../functional_block_analog_current_sense/README.md) | R1, R2 |
| [Switch and sense control](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | P6, R14, R15, R16, RT1 |

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at b5f47a0725](https://github.com/LibreSolar/bms-5s50-sc/tree/b5f47a07253341b1e37ca70cdcb32048ffebe7a9) · [Source manifest](../../config/part_details/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 17 placements, 0 missing models and 0 placements to review. 18 footprints remain unmatched.

Original design from [LibreSolar/bms-5s50-sc](https://github.com/LibreSolar/bms-5s50-sc). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_libre_solar_bms_5s50_sc_switch_n_sense_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The driver controls two switched high-side paths and a precharge branch. Parallel shunts connect the return rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 95 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check switching sequence, external controls and ratings in the source design. This analysis does not establish safe operating limits. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
