# hardware/AIC8800/vsf_aic8800

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_vsfteam_vsf_vsf_aic8800_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_vsfteam_vsf_vsf_aic8800_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 33 eligible references (54.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C0, C2 | 2 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F0 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R0, R1 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R10 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_220000_ohm`](https://oom.lt/electronic_resistor_0402_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | Capacitor_SMD:C_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 100uF | Capacitor_SMD:C_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| D0 | LESD5Z5.0CT1G | Diode_SMD:D_SOD-523 | Component family was inferred, but package size was not. |
| J0 | USB_C_Receptacle_USB2.0 | simonqian:USB_C_Receptacle_Palconn_UTC16-G_DOWN1.6 | Component family was inferred, but package size was not. |
| J3 | Conn_02x05_Counter_Clockwise | simonqian:PinHeader_2x05_P2.54mm_Vertical_SMD_Clockwise | PCB pad count or mounting type conflicts with the inferred part. |
| Q0 | AO3401 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q1 | AO3402 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R5 | NC | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R9 | NC | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R11 | NC | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R12 | NC | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R15 | NC | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| SW0 | SW_Push | simonqian:Key_2Pin_2.9X4.3 | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | simonqian:Key_2Pin_2.9X4.3 | No supported OOMP component family could be inferred. |
| U0 | Module_AIC8800M | simonqian:AIC8800M_M1105 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/vsfteam/vsf)
