# Reverse-engineering/keyboard_whiz/keyboard_whiz

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_keyboard_whiz_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_keyboard_whiz_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **43 of 74 eligible references (58.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 92 other references. The PCB contains 78 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C7, C8, C9, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20 | 18 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J10 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R19, R23 | 3 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R22 | 10 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf`](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | Cc | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C4 | Cc | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| D1 | 1N4148 | Diode_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| D2 | 1N4148 | Diode_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| J2 | 0.5mm | p:FPC_40_0.5mm | Component family was inferred, but package size was not. |
| J3 | 0.8mm | p:FPC_40_0.8mm | Component family was inferred, but package size was not. |
| J4 | 1mm | p:FPC_40_1mm | Component family was inferred, but package size was not. |
| J5 | Raspberry_Pi_2_3 | p:RASPBERRY_PI_HAT | No supported OOMP component family could be inferred. |
| J6 | IO_o1 | Connector_PinHeader_1.27mm:PinHeader_1x08_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J7 | IO_o2 | Connector_PinHeader_1.27mm:PinHeader_1x16_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J8 | IO_o3 | Connector_PinHeader_1.27mm:PinHeader_1x08_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J9 | USB_C_Receptacle_USB2.0 | Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| J11 | BOOT | Connector_PinHeader_1.27mm:PinHeader_1x02_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J12 | QWIIC | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J13 | IO_DT | Connector_PinHeader_2.00mm:PinHeader_1x07_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| R20 | A | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| R21 | B | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| RN1 | 10K | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 10K | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN9 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN10 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN11 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN12 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN13 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN14 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN15 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN16 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | 0x21 | Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | 0x22 | Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | W25Q32JVSS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | AP1117-33 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CRImier/MyKiCad)
