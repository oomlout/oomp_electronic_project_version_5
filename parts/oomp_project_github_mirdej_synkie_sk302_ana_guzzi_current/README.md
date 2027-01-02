# kicad/sk302-Ana-Guzzi/sk302-Ana-Guzzi

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk302_ana_guzzi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk302_ana_guzzi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **13 of 40 eligible references (32.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| N1 | 1 | [`mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R7, R8 | 4 | [`electronic_resistor_0805_1200_ohm`](https://oom.lt/electronic_resistor_0805_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5, R6 | 4 | [`electronic_resistor_0805_300_ohm`](https://oom.lt/electronic_resistor_0805_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0805_75_ohm`](https://oom.lt/electronic_resistor_0805_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B | Component family was inferred, but package size was not. |
| C2 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3528-21_Kemet-B | Component family was inferred, but package size was not. |
| C3 | C | Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C4 | C | Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C5 | C | Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C6 | C | Capacitor_SMD:C_0603_1608Metric_Pad1.08x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB1 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Supply | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J2 | in1 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J3 | in2 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J4 | out-jack | synkie_footprints:MiniJack-PJ301M_1 | Component family was inferred, but package size was not. |
| J5 | in3 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J6 | out1 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J7 | out1 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J8 | out-jack | synkie_footprints:MiniJack-PJ301M_1 | Component family was inferred, but package size was not. |
| J9 | out3 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J10 | in3 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| J11 | out-jack | synkie_footprints:MiniJack-PJ301M_1 | Component family was inferred, but package size was not. |
| J12 | out-jack | synkie_footprints:MiniJack-PJ301M_1 | Component family was inferred, but package size was not. |
| J13 | out3 | synkie_footprints:Solderpad-SYNKIEPAD-2mm | Component family was inferred, but package size was not. |
| RV1 | 100k | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | 100k | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | 100k | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | 100k | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | Max4392 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | Max4392 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
