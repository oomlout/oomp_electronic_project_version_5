# TestRig/v1/TestRig

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rasmus_b_usb_keyboard_adapter_test_rig_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rasmus_b_usb_keyboard_adapter_test_rig_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **3 of 18 eligible references (16.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| MH1, MH2, MH3 | 3 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino_UNO_R3 | Module:Arduino_UNO_R3_WithMountingHoles | No supported OOMP component family could be inferred. |
| J1 | USB_B_Micro | Connector_USB:USB_Micro-B_Molex-105017-0001 | No supported OOMP component family could be inferred. |
| J2 | AVR-ISP-6 | Connector_IDC:IDC-Header_2x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | To DUT | RB-SMD-Connectors:FPC_0.5mm_22p-MOLEX_52437 | Component family was inferred, but package size was not. |
| K1 | PCB Jig 3D model | TestRig:PCB_JIG | No supported OOMP component family could be inferred. |
| K2 | 3D Model Dummy | TestRig:USB_KEYBOARD_ADAPTER_V1.22_DUMMY | No supported OOMP component family could be inferred. |
| TP1 | VBUS | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP2 | USB_D+ | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP3 | USB_D- | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP4 | VCC | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP5 | MISO | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP6 | MOSI | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP7 | SCK | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP8 | ~RST | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |
| TP9 | GND | RB-Connectors:Mill-Max_7911-0-15-20-86-14-11-0 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RasmusB/USB-Keyboard-Adapter)
