# hardware/mm_reflectometer/evalboards/mamx_011036/mamx_011036

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_mamx_011036_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_mamx_011036_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 37 eligible references (45.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C8 | 5 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R8 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_51000_ohm`](https://oom.lt/electronic_resistor_0402_51000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6, R7 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM5Z3V3T1G | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| J1 | Screw_Terminal_01x02 | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MPT-0,5-2-2.54_1x02_P2.54mm_Horizontal | No supported OOMP component family could be inferred. |
| J2 | Conn_Coaxial | jtk_rf_footprints:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J3 | Conn_Coaxial | jtk_rf_footprints:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J4 | Conn_Coaxial | jtk_rf_footprints:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| L1 | BLM18BB471 | Inductor_SMD:L_0402_1005Metric | No supported OOMP component family could be inferred. |
| Q1 | IRLML6401 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | BC848W | Package_TO_SOT_SMD:SOT-323_SC-70 | Component family was inferred, but package size was not. |
| Q3 | IRLML6401 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R2 | 158k | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| TP1 | TestPoint | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| TP2 | TestPoint | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| TP3 | TestPoint | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| TP4 | TestPoint | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| TP5 | TestPoint | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| TP6 | Vdet | TestPoint:TestPoint_Keystone_5015_Micro-Minature | No supported OOMP component family could be inferred. |
| U1 | LM27761 | Package_SON:WSON-8-1EP_2x2mm_P0.5mm_EP0.9x1.6mm | No supported OOMP component family could be inferred. |
| U2 | ADM7170ACPZ-5.0-R7 | Package_DFN_QFN:DFN-8-1EP_3x3mm_P0.5mm_EP1.66x2.38mm | No supported OOMP component family could be inferred. |
| U3 | MAAM-011109 | jtk_rf_footprints:MACOM_LGA9 | No supported OOMP component family could be inferred. |
| U4 | MAMX-011036 | jtk_rf_footprints:AQFN-12-1EP_3x3mm_P0.5mm_EP1.5x1.5mm-MAMX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/loxodes/vna)
