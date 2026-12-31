# mec1723-espi-debugger

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_mec1723_espi_debugger_mec1723_espi_debugger_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_mec1723_espi_debugger_mec1723_espi_debugger_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **38 of 185 eligible references (20.5%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 204 other references. The PCB contains 239 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C16 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C5, C9, C12, C13, C14, C15, C20, C29, C30, C31, C32 | 11 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C10, C11 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C43, C48 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D3, D4, D5 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R13, R17, R45 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R12, R14, R19, R20, R41, R42, R43 | 7 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R46, R47 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R101, R102 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R110 | 1 | [`electronic_resistor_0402_12000_ohm`](https://oom.lt/electronic_resistor_0402_12000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_1u_6.3V_X6S_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C3 | C_1u_6.3V_X6S_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C6 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C7 | C_1u_6.3V_X6S_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C8 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C17 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C18 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C19 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C21 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C22 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C23 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C24 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C25 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C26 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C27 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C28 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C33 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C34 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C35 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C36 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C37 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C38 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C39 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C40 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C41 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C42 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C44 | C_4u7_10V_X7T_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C45 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C46 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C47 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C49 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| D1 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D2 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D6 | ACDA02-41SURKWA-F01 | antmicro-footprints:ACDA02-41SURKWA-F01 | Component family was inferred, but package size was not. |
| D15 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D16 | B340A-13-F | antmicro-footprints:D_SMA | Component family was inferred, but package size was not. |
| H1 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H2 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H3 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| H4 | Spacer_Drill4.4mm_H6mm_9774060360R | antmicro-footprints:Spacer_Drill4.4mm_H6mm_9774060360R | No supported OOMP component family could be inferred. |
| J13 | Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | antmicro-footprints:Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | No supported OOMP component family could be inferred. |
| J14 | Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | antmicro-footprints:Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | No supported OOMP component family could be inferred. |
| J15 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| L1 | L_2u2_5.8A_WE-PMFI-35329222 | antmicro-footprints:L_WE-PMFI-353220 | No supported OOMP component family could be inferred. |
| Q1 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R15 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R18 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R25 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R27 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R29 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R31 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R35 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R48 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R53 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R58 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_160k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R61 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_135k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R67 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R68 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R70 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R72 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R73 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R74 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R75 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R76 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R77 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R78 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R80 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R82 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R83 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R84 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R85 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R86 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R87 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R89 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R90 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R91 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R92 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R93 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R94 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R95 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R96 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R97 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R98 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R99 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R100 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R103 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R104 | R_15k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R105 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R106 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R107 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R108 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R109 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R111 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R112 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R113 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R114 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| SW1 | SW_KSC441J70SHLFS_SMD | antmicro-footprints:SW_KSC441J70SHLFS_SMD | No supported OOMP component family could be inferred. |
| SW2 | SW_KSC441J70SHLFS_SMD | antmicro-footprints:SW_KSC441J70SHLFS_SMD | No supported OOMP component family could be inferred. |
| SW3 | SW_KSC441J70SHLFS_SMD | antmicro-footprints:SW_KSC441J70SHLFS_SMD | No supported OOMP component family could be inferred. |
| TP1 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP11 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP12 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP13 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP14 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP15 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP16 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP17 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | MEC1723N-B0-I/SZ | antmicro-footprints:BGA-169-144_9x9mm_Layout13x13_P0.7mm | No supported OOMP component family could be inferred. |
| U2 | TLV76701_WSON | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U4 | MT25QU01GBBB8_SOIC | antmicro-footprints:SOIC-16_W7.5mm | No supported OOMP component family could be inferred. |
| U5 | SN74AC7541_VQFN | antmicro-footprints:VQFN-20_1EP_4.5x2.5mm_P0.5mm | No supported OOMP component family could be inferred. |
| U6 | SN74AC7541_VQFN | antmicro-footprints:VQFN-20_1EP_4.5x2.5mm_P0.5mm | No supported OOMP component family could be inferred. |
| U7 | FT2232HL-REEL | antmicro-footprints:LQFP-64_10x10mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | Resonator_32.768kHz_ECX-31B | antmicro-footprints:Resonator_SMD_ECS_ECX-31B_3.2x1.5x0.9mm | No supported OOMP component family could be inferred. |
| Y2 | Resonator_12MHz_KX-7 | antmicro-footprints:Resonator_SMD_Geyer_KX-7_3.2x2.5x0.8mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/mec1723-espi-debugger)
