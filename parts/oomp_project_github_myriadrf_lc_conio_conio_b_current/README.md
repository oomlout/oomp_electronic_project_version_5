# hardware/conio-b/KiCAD/conio-b

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_myriadrf_lc_conio_conio_b_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_myriadrf_lc_conio_conio_b_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 23 eligible references (47.8%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MMBZ6V2AL,215 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | MMBZ6V2AL,215 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| H1 | Keystone 7689 | Library:Keystone_7689_RA_PCB_Screw_Terminal | No supported OOMP component family could be inferred. |
| H2 | Keystone 7689 | Library:Keystone_7689_RA_PCB_Screw_Terminal | No supported OOMP component family could be inferred. |
| J1 | Assman A-DS 09 A/KG-T2 | Library:Assman_A-DS_09_AKG-T2_Male_RA_TH_DB9 | No supported OOMP component family could be inferred. |
| J2 | Molex 430450400 | Connector_Molex:Molex_Micro-Fit_3.0_43045-0400_2x02_P3.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | Harwin M22-2020305 | Connector_PinHeader_2.00mm:PinHeader_2x03_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J4 | RS Pro 251-8092 | Connector_PinSocket_2.54mm:PinSocket_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | BSD840NH6327XTSA1 | Package_TO_SOT_SMD:SOT-363_SC-70-6_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | BSD840NH6327XTSA1 | Package_TO_SOT_SMD:SOT-363_SC-70-6_Handsoldering | Component family was inferred, but package size was not. |
| SW1 | 1825027-8 | Library:TE_Connectivity_1825027-8_FSMRA3JH_Pushbutton | No supported OOMP component family could be inferred. |
| U1 | MAX3227CAE+ | Package_SO:SSOP-16_5.3x6.2mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/myriadrf/lc-conio)
