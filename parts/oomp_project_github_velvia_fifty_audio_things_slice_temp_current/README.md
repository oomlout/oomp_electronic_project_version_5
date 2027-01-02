# Workshop/AirPlane/Slice-Temp/Slice-Temp

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_velvia_fifty_audio_things_slice_temp_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_velvia_fifty_audio_things_slice_temp_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 29 eligible references (31.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1, D2, D3, D4 | 4 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H5, H6 | 2 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0805_150_ohm`](https://oom.lt/electronic_resistor_0805_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | M3 | MountingHole:MountingHole_3.2mm_M3_DIN965_Pad | No supported OOMP component family could be inferred. |
| H2 | M3 | MountingHole:MountingHole_3.2mm_M3_DIN965_Pad | No supported OOMP component family could be inferred. |
| H3 | M3 | MountingHole:MountingHole_3.2mm_M3_DIN965_Pad | No supported OOMP component family could be inferred. |
| H4 | M3 | MountingHole:MountingHole_3.2mm_M3_DIN965_Pad | No supported OOMP component family could be inferred. |
| J2 | OPT EURO | AT-Footprints:EURORACK Right Angle | Component family was inferred, but package size was not. |
| J3 | ~ | Connector_PCBEdge:BUS_PCIexpress_x4 | No supported OOMP component family could be inferred. |
| J5 | Audio In | AT-Footprints:AMPHENOL_F33B-1A7Q1-E8C08 | Component family was inferred, but package size was not. |
| J6 | Audio Out | AT-Footprints:AMPHENOL_F33B-1A7Q1-E8C08 | Component family was inferred, but package size was not. |
| J7 | UART | AT-Footprints:CONN_BM03B-SRSS-TBLFSN_JST | Component family was inferred, but package size was not. |
| J8 | I2C | Connector_PinHeader_2.54mm:PinHeader_2x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J9 | Stereo Jack - THT | Connector_Audio:Jack_3.5mm_CUI_SJ1-3514N_Horizontal | No supported OOMP component family could be inferred. |
| J10 | Stereo Jack - THT | Connector_Audio:Jack_3.5mm_CUI_SJ1-3514N_Horizontal | No supported OOMP component family could be inferred. |
| J11 | EXT_INTERFACE_1 | AT-Footprints:AMPHENOL_SFV30R-4STE1HLF - FFC - 30 RA | Component family was inferred, but package size was not. |
| J14 | Daughter | AT-Footprints:AMPHENOL_SFV30R-4STE1HLF - FFC - 30 RA | Component family was inferred, but package size was not. |
| R2 | 500 | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 500 | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| RV1 | PTV09 Pot HZ | Potentiometer_THT:Potentiometer_Bourns_PTV09A-2_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | PTV09 Pot HZ | Potentiometer_THT:Potentiometer_Bourns_PTV09A-2_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | PTV09 Pot HZ | Potentiometer_THT:Potentiometer_Bourns_PTV09A-2_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | Micro Toggle | AT-Footprints:DPDT Micro SW_1825138-7 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/velvia-fifty/AudioThings)
