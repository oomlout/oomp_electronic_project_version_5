# machxo5-espi-debugger

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_machx05_espi_debugger_machxo5_espi_debugger_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_machx05_espi_debugger_machxo5_espi_debugger_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **64 of 224 eligible references (28.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 162 other references. The PCB contains 243 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10, C11, C16, C17, C21, C22, C24, C25, C26, C27, C28, C29, C30, C33, C34, C35, C36, C37, C38, C39, C40, C41, C42, C43, C44, C45, C56, C57, C81, C82 | 33 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C68 | 1 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4, D5, D6, D8, D9, D10, D11, D12, D13, D14, D15 | 14 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R14 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R38, R39, R40, R41, R50, R51, R52, R53, R54, R55, R56, R57, R58 | 13 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C5 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C6 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C7 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C8 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C9 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C12 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C13 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C14 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C15 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C18 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C19 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C20 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C23 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C31 | C_1u_6.3V_X6S_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C32 | C_1u_6.3V_X6S_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C46 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C47 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C48 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C49 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C50 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C51 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C52 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C53 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C54 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C55 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C58 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C59 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C60 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C61 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C62 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C63 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C64 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C65 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C66 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C67 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C69 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C70 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C71 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C72 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C73 | C_18p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C74 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C75 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C76 | C_10u_6.3V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 6.3V. |
| C77 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C78 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C79 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C80 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C83 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C84 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C85 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C86 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C87 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C88 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C90 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C91 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C92 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C93 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C94 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C95 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C96 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C97 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| D7 | ACDA02-41SURKWA-F01 | antmicro-footprints:ACDA02-41SURKWA-F01 | Component family was inferred, but package size was not. |
| D16 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D17 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| FB1 | FB_120Z_1.2A_TDK-MPZ_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | FB_120Z_1.2A_TDK-MPZ_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB3 | FB_120Z_1.2A_TDK-MPZ_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB4 | FB_120Z_1.2A_TDK-MPZ_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| H1 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H2 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H3 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H4 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| J2 | PinHeader_2x5_P1.27mm_SMD | antmicro-footprints:PinHeader_2x5_P1.27mm_SMD | Component family was inferred, but package size was not. |
| J3 | PinHeader_2x5_P1.27mm_SMD | antmicro-footprints:PinHeader_2x5_P1.27mm_SMD | Component family was inferred, but package size was not. |
| J4 | Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | antmicro-footprints:Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | No supported OOMP component family could be inferred. |
| J5 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| L1 | L_2u2_5.8A_WE-PMFI-35329222 | antmicro-footprints:L_WE-PMFI-353220 | No supported OOMP component family could be inferred. |
| L2 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| Q1 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q2 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q3 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R10 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_160k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R23 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R27 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R29 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_135k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R33 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R34 | R_20k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R35 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R37 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R42 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R44 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R45 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R46 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R47 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R48 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R49 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R61 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R62 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R65 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R68 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R69 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R70 | R_15k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R71 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R72 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R73 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R74 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R75 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R76 | R_12k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R77 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R78 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R80 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R82 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R83 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R84 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| SW1 | SW_KSC441J70SHLFS_SMD | antmicro-footprints:SW_KSC441J70SHLFS_SMD | No supported OOMP component family could be inferred. |
| SW2 | SW_KSC441J70SHLFS_SMD | antmicro-footprints:SW_KSC441J70SHLFS_SMD | No supported OOMP component family could be inferred. |
| TP1 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP7 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP8 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | LFMXO5-25-7BBG400C | antmicro-footprints:BGA-400-17x17x0.8mm_Layout20x20_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | TLV76701_WSON | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U4 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U5 | SN74AC7541_VQFN | antmicro-footprints:VQFN-20_1EP_4.5x2.5mm_P0.5mm | No supported OOMP component family could be inferred. |
| U6 | SN74AC7541_VQFN | antmicro-footprints:VQFN-20_1EP_4.5x2.5mm_P0.5mm | No supported OOMP component family could be inferred. |
| U7 | FT2232HL-REEL | antmicro-footprints:LQFP-64_10x10mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | Oscillator_125MHz_ASEMB | antmicro-footprints:Oscillator_SMD_Abracon_ASEMB_3.2x2.5mm | No supported OOMP component family could be inferred. |
| Y2 | Resonator_12MHz_KX-7 | antmicro-footprints:Resonator_SMD_Geyer_KX-7_3.2x2.5x0.8mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/machx05-espi-debugger)
