# kicad/sk053-audio2cv/sk053-audio2cv

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk053_audio2cv_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk053_audio2cv_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 41 eligible references (58.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C10, C18, C19, C28, C29 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C30 | 1 | [`electronic_capacitor_0805_22_nano_farad`](https://oom.lt/electronic_capacitor_0805_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2 | 1 | [`mechanical_mounting_hole_6_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_6_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R20, R30 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R15 | 2 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R14, R16, R17, R22, R32 | 6 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R31 | 2 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R21 | 1 | [`electronic_resistor_0805_270000_ohm`](https://oom.lt/electronic_resistor_0805_270000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R23, R33 | 2 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CV_OUT_1 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| CV_OUT_2 | 3,17/1,1 | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| H1 | NMJ6HF-S | synkie_frontplate_footprints:NMJ6HF-S-Panelmount | Component family was inferred, but package size was not. |
| IC10 | TL072 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| IC20 | TL072 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| J1 | Conn_01x03_Pin | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J2 | Conn_01x03_Pin | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J3 | JACK SLEEVE | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J10 | JAck_Switch_break | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| J11 | JACK Line in | anyma_footprints:smd-2pin | Component family was inferred, but package size was not. |
| MK10 | Microphone_Condenser | anyma_footprints:smd-2pin | No supported OOMP component family could be inferred. |
| N2 | Housing_Pad | synkie_frontplate_footprints:Frontplate_20mm | No supported OOMP component family could be inferred. |
| RV10 | 100k | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
