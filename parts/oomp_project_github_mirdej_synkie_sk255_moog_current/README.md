# kicad/sk255-moog/sk255-moog

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk255_moog_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk255_moog_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 50 eligible references (56.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C15, C16, C17 | 4 | [`electronic_capacitor_0805_47_nano_farad`](https://oom.lt/electronic_capacitor_0805_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C6, C13, C14 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0805_100_pico_farad`](https://oom.lt/electronic_capacitor_0805_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R6 | 4 | [`electronic_resistor_0805_75_ohm`](https://oom.lt/electronic_resistor_0805_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R10, R11, R12 | 5 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R15 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R16, R17, R19 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R18 | 1 | [`electronic_resistor_0805_470000_ohm`](https://oom.lt/electronic_resistor_0805_470000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 100u | synkie_footprints:CP_EIA-3528-21_Kemet-B_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| C10 | CP | synkie_footprints:C_1206_3216Metric_Pad1.42x1.75mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C11 | CP | synkie_footprints:C_1206_3216Metric_Pad1.42x1.75mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | OUTPUT | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J2 | Conn_01x03 | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | INPUT | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J4 | CV-IN | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| Q1 | PEMX1 | synkie_footprints:SOT-666 | Component family was inferred, but package size was not. |
| Q2 | PEMX1 | synkie_footprints:SOT-666 | Component family was inferred, but package size was not. |
| Q3 | PEMX1 | synkie_footprints:SOT-666 | Component family was inferred, but package size was not. |
| Q4 | PEMX1 | synkie_footprints:SOT-666 | Component family was inferred, but package size was not. |
| Q5 | PEMX1 | synkie_footprints:SOT-666 | Component family was inferred, but package size was not. |
| Q11 | Trans_NPN_Generic | synkie_footprints:SOT-23_BEC | Component family was inferred, but package size was not. |
| R20 | 53k | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| RV1 | niederohmig | synkie_footprints:Potentiometer_Alps_RK09K_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MAX4194 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | TL062 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | TL062 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
