# FREENFET3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_freenfet3_freenfet3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_freenfet3_freenfet3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 23 eligible references (52.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5, R6, R7, R9 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | DRAIN | 1X01LARGE | Component family was inferred, but package size was not. |
| D2 | DRAIN | 1X01LARGE | Component family was inferred, but package size was not. |
| D3 | DRAIN | 1X01LARGE | Component family was inferred, but package size was not. |
| IC1 | WS2811-SOP8 | SO08-SKINNYPADS | No supported OOMP component family could be inferred. |
| Q1 | NTD5867NLT4G | DPACK | Component family was inferred, but package size was not. |
| Q2 | NTD5867NLT4G | DPACK | Component family was inferred, but package size was not. |
| Q3 | NTD5867NLT4G | DPACK | Component family was inferred, but package size was not. |
| Q4 | RJU003N03 | SOT32-3 | Component family was inferred, but package size was not. |
| Q5 | RJU003N03 | SOT32-3 | Component family was inferred, but package size was not. |
| Q6 | RJU003N03 | SOT32-3 | Component family was inferred, but package size was not. |
| SOURCE0 | SOURCE | 1X01LARGE | Oversized single terminal. A one-pin header and a wire connection are not interchangeable. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/FREENFET3)


<!-- square:start -->
## Inside the board

[board_pattern_drive_mosfet](../board_pattern_drive_mosfet/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [WS2811 serial controller](oomp_normalized/presentation/modules/B1.svg) | [functional_block_lighting_controller](../functional_block_lighting_controller/README.md) | IC1, C1, SJ1 |
| [MOSFET channel 1](oomp_normalized/presentation/modules/B2.svg) | [functional_block_drive_mosfet](../functional_block_drive_mosfet/README.md) | Q1, D1, Q4, R1, R2, R5 |
| [MOSFET channel 2](oomp_normalized/presentation/modules/B3.svg) | [functional_block_drive_mosfet](../functional_block_drive_mosfet/README.md) | Q2, D2, Q5, R3, R4, R6 |
| [MOSFET channel 3](oomp_normalized/presentation/modules/B4.svg) | [functional_block_drive_mosfet](../functional_block_drive_mosfet/README.md) | Q3, D3, Q6, R7, R8, R9 |
| [Chain and return](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | J1, J2, SOURCE0 |

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

[Source at 944177edde](https://github.com/freetronics/FREENFET3/tree/944177eddeb6873c9d85916ae6bf16b7354c22f7) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 12 placements, 0 missing models and 0 placements to review. 11 footprints remain unmatched.

Original design from [freetronics/FREENFET3](https://github.com/freetronics/FREENFET3). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/original/upstream/1-README.md) · [2-Changes.txt](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/original/upstream/2-Changes.txt) · [3-Contrib.txt](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/original/upstream/3-Contrib.txt) · [4-License_TAPR.txt](../../config/part_details/oomp_project_github_freetronics_freenfet3_freenfet3_current/original/upstream/4-License_TAPR.txt)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Three WS2811 outputs control separate MOSFET switches with a common return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The D1, D2 and D3 labels denote drain contacts. Verify pinout and external load protection.
<!-- catalogue-blocks:end -->
