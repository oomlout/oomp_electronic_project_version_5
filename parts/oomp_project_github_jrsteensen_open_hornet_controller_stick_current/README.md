# ECAD/PCBs/Functional PCBs/CONTROLLER_Stick/CONTROLLER_Stick

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jrsteensen_open_hornet_controller_stick_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jrsteensen_open_hornet_controller_stick_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 15 eligible references (33.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | X/ROLL | OH_Footprints:JST_PH_S6B-PH-K_1x06_P2.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J2 | Y/PITCH | OH_Footprints:JST_PH_S6B-PH-K_1x06_P2.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J3 | Z/AUX | OH_Footprints:JST_PH_S6B-PH-K_1x06_P2.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J4 | TM GRIP | OH_Footprints:JST_PH_S5B-PH-K_1x05_P2.00mm_Horizontal | No supported OOMP component family could be inferred. |
| Q1 | IRLML6402TRPBF | OH_Footprints:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | IRLML6402TRPBF | OH_Footprints:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | 2N7002 | OH_Footprints:SOT-23 | Component family was inferred, but package size was not. |
| SW1 | RESET | OH_Footprints:SMD-SW-4_5.1x5.1 | No supported OOMP component family could be inferred. |
| U1 | ProMicro | Package_DIP:DIP-24_W15.24mm_Socket | No supported OOMP component family could be inferred. |
| unannotated_00000000 | PWR_FLAG | — | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jrsteensen/OpenHornet)
