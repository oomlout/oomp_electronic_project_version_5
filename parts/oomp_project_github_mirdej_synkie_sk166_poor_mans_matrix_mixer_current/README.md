# kicad/sk166-poor-mans-matrix-mixer/sk166-poor-mans-matrix-mixer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk166_poor_mans_matrix_mixer_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk166_poor_mans_matrix_mixer_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 70 eligible references (57.1%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 70 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C9, C10, C11, C12 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R8 | 3 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7, R16, R18, R26, R33 | 9 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R13, R14, R15, R20, R21, R22, R23, R24, R25, R27, R28, R29, R30, R31, R32 | 18 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 10uTantal | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 10uTantal | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Power | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J2 | Output | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J3 | Conn_01x03 | Connector_Molex:Molex_PicoBlade_53398-0371_1x03-1MP_P1.25mm_Vertical | Component family was inferred, but package size was not. |
| J4 | Input | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J5 | Input | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J6 | Output | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J7 | Input | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J9 | Output | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| N1 | Housing_Pad | synkie_frontplate_footprints:Frontplate_40mm | No supported OOMP component family could be inferred. |
| RV3 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV5 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV6 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV7 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV8 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV9 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV10 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV11 | 10k | synkie_frontplate_footprints:Alps_RK097_Frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
