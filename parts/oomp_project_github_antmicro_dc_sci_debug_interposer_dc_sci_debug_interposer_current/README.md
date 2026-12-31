# dc-sci-debug-interposer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_dc_sci_debug_interposer_dc_sci_debug_interposer_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_dc_sci_debug_interposer_dc_sci_debug_interposer_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **32 of 258 eligible references (12.4%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 139 other references. The PCB contains 288 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C5, C7, C8, C10, C11, C12, C13, C14, C19, C20, C21, C22, C23, C24, C29, C30, C31 | 19 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C36 | 1 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D9, D10, D11, D12, D13 | 5 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R135, R136, R137, R174, R175, R177 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R140 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C2 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C6 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C9 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C15 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C16 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C17 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C18 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C25 | C_10u_16V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 16V. |
| C26 | C_100n_50V_X8L_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 50V, X8L. |
| C27 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C28 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C32 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C33 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C34 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C35 | C_12p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C37 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C38 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C39 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| D1 | TPD2E2U06_SC70 | antmicro-footprints:SC70-3 | Component family was inferred, but package size was not. |
| D2 | ESDA25P35-1U1M | antmicro-footprints:QFN-2L_1.6x1x0.55mm | Component family was inferred, but package size was not. |
| D5 | TPD2E2U06_SC70 | antmicro-footprints:SC70-3 | Component family was inferred, but package size was not. |
| D6 | ESDA25P35-1U1M | antmicro-footprints:QFN-2L_1.6x1x0.55mm | Component family was inferred, but package size was not. |
| D8 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| J1 | Socket_DC-SCM-2.1_2x84_Rev-1-1_CUSTOM | antmicro-footprints:Socket_DC-SCM-2.1_2x84_Rev-1-1 | No supported OOMP component family could be inferred. |
| J2 | PCB-Edge_DC-SCM-2.1_2x84_Rev-1-1 | antmicro-footprints:PCB-Edge_DC-SCM-2.1_2x84_Rev-1-1 | No supported OOMP component family could be inferred. |
| J3 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J4 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J5 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J6 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J7 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J8 | Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | antmicro-footprints:Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | No supported OOMP component family could be inferred. |
| J9 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J10 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J11 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J12 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J13 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J15 | Socket_SOP2-16_ACA-SPI-006-K01_Flash_CUSTOM | antmicro-footprints:Socket_SOP2-16_ACA-SPI-006-K01 | No supported OOMP component family could be inferred. |
| J16 | Socket_SOP2-16_ACA-SPI-006-K01_Flash_CUSTOM | antmicro-footprints:Socket_SOP2-16_ACA-SPI-006-K01 | No supported OOMP component family could be inferred. |
| J17 | PinHeader_2x5_P2.54mm_SMD | antmicro-footprints:PinHeader_2x5_P2.54mm_SMD | PCB pad count or mounting type conflicts with the inferred part. |
| J18 | Molex_PicoBlade_1x4_0533980471 | antmicro-footprints:Conn_Molex_PicoBlade_1x4_0533980471 | Component family was inferred, but package size was not. |
| J19 | Molex_PicoBlade_1x4_0533980471 | antmicro-footprints:Conn_Molex_PicoBlade_1x4_0533980471 | Component family was inferred, but package size was not. |
| L3 | L_3u3_6.6A_XEL4030 | antmicro-footprints:L_Coilcraft-XEL4030 | No supported OOMP component family could be inferred. |
| Q3 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q6 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R2 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R10 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R14 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R23 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R24 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R25 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R27 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R29 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R31 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R35 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R40 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R41 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R42 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R44 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R45 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R46 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R47 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R48 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R49 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R50 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R53 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R55 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R56 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R57 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R58 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R61 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R62 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R65 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R68 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R69 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R70 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R71 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R72 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R73 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R74 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R75 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R76 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R77 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R78 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R80 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R82 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R83 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R84 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R85 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R86 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R87 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R89 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R90 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R91 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R92 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R93 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R94 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R95 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R96 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R97 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R98 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R99 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R100 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R101 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R104 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R105 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R106 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R107 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R108 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R109 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R110 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R111 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R112 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R113 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R114 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R115 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R116 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R117 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R118 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R119 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R120 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R121 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R122 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R123 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R124 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R125 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R126 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R127 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R128 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R131 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R132 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R133 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R141 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R142 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R143 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R144 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R145 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R151 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R154 | R_1M_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R155 | R_470R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R156 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R157 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R158 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R159 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R160 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R161 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R163 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R164 | R_31k6_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R165 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R166 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R167 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R168 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R169 | R_160k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R170 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R171 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R172 | R_52k3_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R173 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R176 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R178 | R_316k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R179 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R180 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R181 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R182 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R183 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R184 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R185 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R186 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R188 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R189 | R_50R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R190 | R_50R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R191 | R_50R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R192 | R_50R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R193 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R194 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R195 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R196 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R197 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| U1 | TLV76701_WSON | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U2 | UPD720202K8-711-BAA-A | antmicro-footprints:QFN-48-1EP_7x7mm | No supported OOMP component family could be inferred. |
| U5 | W25Q80DV_USON | antmicro-footprints:USON-8_2x3mm_P0.5mm | No supported OOMP component family could be inferred. |
| U7 | TLV76701_WSON | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U8 | TLV76701_WSON | antmicro-footprints:WSON-6-1EP_2x2mm_P0.65mm | No supported OOMP component family could be inferred. |
| U10 | AP62301_TSOT | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| Y1 | Resonator_24MHz_ECX-1247 | antmicro-footprints:Resonator_SMD_ECS_ECX-1247_1.6x1.2x0.3mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/dc-sci-debug-interposer)
