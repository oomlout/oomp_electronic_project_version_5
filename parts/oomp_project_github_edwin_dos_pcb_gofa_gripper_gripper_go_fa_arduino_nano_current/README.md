# ArduinoNano/GripperGoFa_ArduinoNano

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_edwin_dos_pcb_gofa_gripper_gripper_go_fa_arduino_nano_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_edwin_dos_pcb_gofa_gripper_gripper_go_fa_arduino_nano_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 18 eligible references (16.7%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H2 | 1 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino_Nano_Every | Module:Arduino_Nano | No supported OOMP component family could be inferred. |
| C1 | C | Capacitor_SMD:C_1210_3225Metric | The component value could not be normalized into an OOMP ID. |
| D1 | D | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | VCC | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Servo | Connector_PinSocket_2.54mm:PinSocket_1x03_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | FSR | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | Magnet | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| K1 | SRD-05VDC-SL-C | Relay_THT:RELAY_SRD-05VDC-SL-C | No supported OOMP component family could be inferred. |
| PS1 | TEL_8-2411 | TestPoint:TEL82411 | No supported OOMP component family could be inferred. |
| R1 | 10k | Resistor_SMD:R_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 10k | Resistor_SMD:R_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 2k7 | Resistor_SMD:R_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 2k7 | Resistor_SMD:R_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| R7 | R | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| U1 | HCPL-2631 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/edwinDOS/pcb_gofa_gripper)
