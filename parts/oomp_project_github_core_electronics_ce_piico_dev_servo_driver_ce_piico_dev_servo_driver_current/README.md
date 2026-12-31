# PCB/CE-PiicoDev-Servo-Driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_servo_driver_ce_piico_dev_servo_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_servo_driver_ce_piico_dev_servo_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 29 eligible references (44.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 70 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R8, R9 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| H2 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| H3 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| H4 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| J1 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J2 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | Conn_01x03_Male | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical_SMD_Pin1Left | PCB pad count or mounting type conflicts with the inferred part. |
| J4 | Conn_01x03_Male | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical_SMD_Pin1Left | PCB pad count or mounting type conflicts with the inferred part. |
| J5 | Conn_01x03_Male | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical_SMD_Pin1Left | PCB pad count or mounting type conflicts with the inferred part. |
| J8 | USB_C_Receptacle_USB2.0 | CoreElectronics_Components:USB_C_Receptacle_HRO_TYPE-C-31-M-12-with-paste | Component family was inferred, but package size was not. |
| J9 | USB_C_Receptacle_USB2.0 | CoreElectronics_Components:USB_C_Receptacle_HRO_TYPE-C-31-M-12-with-paste | Component family was inferred, but package size was not. |
| J10 | Breakout Header | CoreElectronics_Components:PiicoDev_header_4pin | Component family was inferred, but package size was not. |
| J11 | Conn_01x03_Male | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical_SMD_Pin1Left | PCB pad count or mounting type conflicts with the inferred part. |
| NT1 | NetTie_2 | NetTie:NetTie-2_SMD_Pad2.0mm | No supported OOMP component family could be inferred. |
| SW1 | SW_DIP_x02 | CoreElectronics_Components:SW_DIP_x02_Slide_CHS-02A1 | No supported OOMP component family could be inferred. |
| U1 | PCA9685PW | Package_SO:TSSOP-28_4.4x9.7mm_P0.65mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CoreElectronics/CE-PiicoDev-Servo-Driver)
