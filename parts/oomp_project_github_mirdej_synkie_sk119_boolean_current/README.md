# kicad/sk119-boolean/sk119-boolean

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk119_boolean_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk119_boolean_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 44 eligible references (63.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C5, C6, C9 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C8 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| N1 | 1 | [`mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_x_5_mm_slot_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R10 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6, R8, R9, R12, R13, R14, R15, R16, R17 | 10 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R11, R18, R19 | 6 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1800_ohm`](https://oom.lt/electronic_resistor_0603_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| board_only_5f5bff3d | — | clipboard:1dd75c43-08ba-4e54-ac6a-8d954e368d0b | No supported OOMP component family could be inferred. |
| D1 | BAT54S-L44 | synkie_footprints:SOT-23 | Component family was inferred, but package size was not. |
| D6 | BAT54S-L44 | synkie_footprints:SOT-23 | Component family was inferred, but package size was not. |
| FB2 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| IC1 | LM311D | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| IC2 | LM311D | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| In1 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| In2 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J10 | Supply | anyma_footprints:smd-3pin | Component family was inferred, but package size was not. |
| OUT1 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| OUT2 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| RV1 | 500 | Potentiometer_SMD:Potentiometer_Bourns_3314J_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SW_DIP_x04 | synkie_frontplate_footprints:CFS-0403TB-Bottom-Entry | No supported OOMP component family could be inferred. |
| SW2 | SW_DIP_x04 | synkie_frontplate_footprints:CFS-0403TB-Bottom-Entry | No supported OOMP component family could be inferred. |
| U1 | CD74AC153M96 | Package_SO:SOP-16_4.4x10.4mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
