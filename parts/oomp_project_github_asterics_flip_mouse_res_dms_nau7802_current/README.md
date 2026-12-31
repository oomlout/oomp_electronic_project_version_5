# Hardware/PCB-design/sensorboard_NAU/RES-DMS-NAU7802

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_res_dms_nau7802_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_res_dms_nau7802_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 32 eligible references (53.1%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C7 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6 | 4 | [`electronic_resistor_0603_47_ohm`](https://oom.lt/electronic_resistor_0603_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x06 | Project:690367280676 | Component family was inferred, but package size was not. |
| J2 | straingauge | Project:straingauges | Component family was inferred, but package size was not. |
| J4 | straingauge | Project:straingauges | Component family was inferred, but package size was not. |
| J5 | straingauge | Project:straingauges | Component family was inferred, but package size was not. |
| J6 | straingauge | Project:straingauges | Component family was inferred, but package size was not. |
| R7 | DNP (1k RMCF) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R8 | DNP (1k RMCF) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R9 | DNP (1k RMCF) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R10 | DNP (1k RMCF) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R11 | DNP (1k) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R12 | DNP (1k) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R13 | DNP (1k) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| R14 | DNP (1k) | Resistor_SMD:R_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| RN1 | CAY16-1001F4LF | Resistor_SMD:R_Array_Convex_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | NAU7802-SGI | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/asterics/FLipMouse)
