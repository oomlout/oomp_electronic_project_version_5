# misc-models/KeyboardTester/DecentKeyboardTester

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bleroy_3d_junkyard_decent_keyboard_tester_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_bleroy_3d_junkyard_decent_keyboard_tester_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **142 of 276 eligible references (51.4%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 284 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C5, C6, C7, C8, C9, C10, C14, C18, C19, C20, C21, C22, C23, C24, C25, C26, C27, C28, C29, C30, C31, C32, C33, C34, C35, C36, C37, C38, C39, C40, C41, C42, C43, C44, C45, C46, C47, C48, C49, C50, C51, C52, C53, C54, C55, C56, C57, C58, C59, C60, C61, C62, C63, C64, C65, C66, C67, C68, C69, C70, C71, C72, C73, C74, C75, C76, C77, C78, C79, C80, C81, C82, C83, C84, C85, C86, C87, C88, C89, C90, C91, C92, C93, C94, C95, C96, C97, C98, C99, C100, C101, C102, C103, C104, C105, C106, C107, C108, C109, C110, C111, C112, C113, C114, C115, C116, C117, C118, C119, C120, C121, C122, C123, C124, C125, C126, C127, C128, C129 | 122 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C11 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C13 | 2 | [`electronic_capacitor_0402_15_pico_farad`](https://oom.lt/electronic_capacitor_0402_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15, C16, C17 | 3 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R10 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0805_27_ohm`](https://oom.lt/electronic_resistor_0805_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D2 | MBR120VLSFT1G | Diode_SMD:Nexperia_CFP3_SOD-123W | Component family was inferred, but package size was not. |
| D3 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D4 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D5 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D6 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D7 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D8 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D9 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D10 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D11 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D12 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D13 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D14 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D15 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D16 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D17 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D18 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D19 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D20 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D21 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D22 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D23 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D24 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D25 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D26 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D27 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D28 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D29 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D30 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D31 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D32 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D33 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D34 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D35 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D36 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D37 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D38 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D39 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D40 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D41 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D42 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D43 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D44 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D45 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D46 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D47 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D48 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D49 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D50 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D51 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D52 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D53 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D54 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D55 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D56 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D57 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D58 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D59 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D60 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D61 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D62 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D63 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D64 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D65 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D66 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D67 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D68 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D69 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D70 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D71 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D72 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D73 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D74 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D75 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D76 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D77 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D78 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D79 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D80 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D81 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D82 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D83 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D84 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D85 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D86 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D87 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D88 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D89 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D90 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D91 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D92 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D93 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D94 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D95 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D96 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D97 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D98 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D99 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D100 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D101 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D102 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D103 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D104 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D105 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D106 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D107 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D108 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D109 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D110 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D111 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D112 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| D113 | SK6805 | DecenTKL:SK6809-EC15 | Component family was inferred, but package size was not. |
| J1 | Conn_01x24 | Connector_PinSocket_2.54mm:PinSocket_1x24_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x18 | Connector_PinSocket_2.54mm:PinSocket_1x18_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Conn_01x22 | Connector_PinSocket_2.54mm:PinSocket_1x22_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | Conn_01x15 | Connector_PinSocket_2.54mm:PinSocket_1x15_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | SM03B-SRSS-TB | Connector_JST:JST_SH_BM03B-SRSS-TB_1x03-1MP_P1.00mm_Vertical | Component family was inferred, but package size was not. |
| J6 | USB_B_Micro | Connector_USB:USB_Micro-AB_Molex_47590-0001 | No supported OOMP component family could be inferred. |
| J7 | Barrel_Jack | Connector_BarrelJack:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| J8 | Conn_01x04 | DecenTKL:OLED_modeule_0_91_128x32_I2C | Component family was inferred, but package size was not. |
| J9 | Conn_01x04 | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J10 | Conn_01x03 | Connector_JST:JST_SH_SM03B-SRSS-TB_1x03-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J11 | Conn_2Rows-15Pins | Connector_Dsub:DSUB-15_Male_Horizontal_P2.77x2.84mm_EdgePinOffset4.94mm_Housed_MountingHolesOffset7.48mm | Component family was inferred, but package size was not. |
| Q1 | DMG2305UX | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| REF** | Polarity_Center_Positive_6mm_SilkScreen | Symbol:Polarity_Center_Positive_6mm_SilkScreen | No supported OOMP component family could be inferred. |
| SW1 | SW_TACTILE | DecenTKL:Tactile_Switch_Basic_XKB_TS-1187A | No supported OOMP component family could be inferred. |
| SW2 | SW_TACTILE | DecenTKL:Tactile_Switch_Basic_XKB_TS-1187A | No supported OOMP component family could be inferred. |
| SW3 | POWER SWITCH | Button_Switch_SMD:SW_SPDT_PCM12 | Component family was inferred, but package size was not. |
| SW4 | SW_TACTILE | DecenTKL:Tactile_Switch_Basic_XKB_TS-1187A | No supported OOMP component family could be inferred. |
| U2 | W25Q128JVS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | NCP1117-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| USB1-1 | USB_A | Connector_USB:USB_A_Molex_67643_Horizontal | No supported OOMP component family could be inferred. |
| X1 | 12MHz | Crystal:Crystal_SMD_Abracon_ABM8AIG-4Pin_3.2x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/bleroy/3d-junkyard)
