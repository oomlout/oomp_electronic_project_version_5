# kicad/sk245-oscar-vcf-vca/sk245-oscar-cv-in/sk245-oscar-cv-in

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk245_oscar_cv_in_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk245_oscar_cv_in_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **35 of 56 eligible references (62.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R8, R11, R14, R17, R20, R23 | 8 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R6, R7, R9, R10, R12, R13, R15, R16, R18, R19, R21, R22, R24, R25 | 17 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_01x03 | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | CV-IN-(0V-1V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J3 | CV-OUT(-5V to +5V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J4 | Conn_01x03 | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | CV-IN-(0V-1V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J6 | CV-OUT(-5V to +5V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J7 | CV-IN-(0V-1V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J8 | CV-OUT(-5V to +5V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J9 | CV-IN-(0V-1V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J10 | CV-OUT(-5V to +5V) | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| RV1 | R_POT | synkie_footprints:Potentiometer_Alps_RK09K_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | R_POT | synkie_footprints:Potentiometer_Alps_RK09K_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | R_POT | synkie_footprints:Potentiometer_Alps_RK09K_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | R_POT | synkie_footprints:Potentiometer_Alps_RK09K_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | TLV272 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | ADR510 | synkie_footprints:SOT-23 | No supported OOMP component family could be inferred. |
| U3 | TLV272 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | TLV272 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | TLV272 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
