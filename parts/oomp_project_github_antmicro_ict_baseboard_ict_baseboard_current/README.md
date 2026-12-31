# ict-baseboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ict_baseboard_ict_baseboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ict_baseboard_ict_baseboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 271 eligible references (14.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 177 other references. The PCB contains 277 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C32 | 1 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C33 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D3, D4, D5, D6, D12, D14 | 6 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB3 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R7, R73 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R8, R54, R55, R74 | 4 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R11, R12, R21, R22, R23, R24, R25, R26, R27, R28, R29, R30, R32, R35, R36, R37, R38, R39, R48, R51, R53, R101 | 22 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C2 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C3 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C4 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C5 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C6 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C7 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C8 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C9 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C10 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C11 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C12 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C13 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C14 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C15 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C16 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C17 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C18 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C19 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C20 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C21 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C22 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C23 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C24 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C25 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C26 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C27 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C28 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C29 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C30 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C31 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C34 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C35 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C36 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C37 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C38 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C39 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C40 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C41 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C42 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C43 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C44 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C45 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C46 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C47 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C48 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C49 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C50 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C51 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C52 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| D1 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D2 | TPD2E009_SOT-9X3 | antmicro-footprints:SOT-723 | Component family was inferred, but package size was not. |
| D7 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D8 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D9 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D10 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D11 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D13 | PESD5Z3.3 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D31 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D32 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D33 | AXGD10402KR | antmicro-footprints:D_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| FB1 | FB_600Z_0.3A_Murata-BLM15AG_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | FB_600Z_0.3A_Murata-BLM15AG_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| H1 | Spacer_Drill3.7mm_H5mm_9774050151R | antmicro-footprints:Spacer_Drill3.7mm_H5mm_9774050151R | No supported OOMP component family could be inferred. |
| H2 | Spacer_Drill3.7mm_H5mm_9774050151R | antmicro-footprints:Spacer_Drill3.7mm_H5mm_9774050151R | No supported OOMP component family could be inferred. |
| H3 | Spacer_Drill3.7mm_H5mm_9774050151R | antmicro-footprints:Spacer_Drill3.7mm_H5mm_9774050151R | No supported OOMP component family could be inferred. |
| H4 | Spacer_Drill3.7mm_H5mm_9774050151R | antmicro-footprints:Spacer_Drill3.7mm_H5mm_9774050151R | No supported OOMP component family could be inferred. |
| H5 | Spacer_Drill3.7mm_H5mm_9774050151R | antmicro-footprints:Spacer_Drill3.7mm_H5mm_9774050151R | No supported OOMP component family could be inferred. |
| J1 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J2 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J3 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J4 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J5 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J6 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J7 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J8 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J9 | PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x6_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J17 | BarrelJack_Pin2mm_MJ-179PH | antmicro-footprints:BarrelJack_Pin2mm_MJ-179PH | No supported OOMP component family could be inferred. |
| L1 | L_1u_20A_Bourns-SRP6050CA | antmicro-footprints:L_Bourns-SRP6050CA | No supported OOMP component family could be inferred. |
| L2 | L_2u2_1.6A_1210 | antmicro-footprints:L_1210_3225Metric | No supported OOMP component family could be inferred. |
| LS1 | CMI-9705-0380-SMT-TR | antmicro-footprints:Buzzer_SMD_CMI-9705-0380-SMT-TR | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| Q1 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q2 | SSM3J332R | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q3 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q4 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_12k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R10 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R13 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R14 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R31 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R33 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R40 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R42 | R_499k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_20k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R44 | R_2k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R45 | R_499k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R46 | R_73k2_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R47 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R49 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R56 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R58 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R61 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R65 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R68 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R69 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R80 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R81 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R82 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R83 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R84 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R85 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R86 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R87 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R88 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R89 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R90 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R91 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R92 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R93 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R94 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R100 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R120 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| SW1 | SW_JF-15CKCGNP2 | antmicro-footprints:SW_JF-15CKCGNP2 | No supported OOMP component family could be inferred. |
| TP1 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP4 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP5 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP6 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP7 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP8 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP9 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP10 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP11 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP12 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP13 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP14 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP15 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP16 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP17 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP18 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP19 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP20 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP21 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP22 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP23 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP24 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP25 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP26 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP27 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP28 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP29 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP30 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP31 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP32 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP33 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP34 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP35 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP36 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP37 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP38 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP39 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP40 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP41 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP42 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP43 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP44 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP45 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP46 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP47 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP48 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP49 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP50 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP51 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP52 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP53 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP54 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP55 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP56 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP57 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP58 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP59 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP60 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP61 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP62 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP63 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP64 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP65 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP66 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP67 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | FT4232H_VQFN | antmicro-footprints:QFN-56-1EP_8x8mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | PCA9539AHF | antmicro-footprints:QFN-24-1EP_4x4mm_P0.5_EP2.1x2.1mm | No supported OOMP component family could be inferred. |
| U3 | ADS7828 | antmicro-footprints:TSSOP-16_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U4 | PCA9539AHF | antmicro-footprints:QFN-24-1EP_4x4mm_P0.5_EP2.1x2.1mm | No supported OOMP component family could be inferred. |
| U5 | SIC431AED-T1-GE3 | antmicro-footprints:MLP44-24L_4x4x0.75mm | No supported OOMP component family could be inferred. |
| U6 | LM3671MF-3.3_SOT | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U7 | ADS7828 | antmicro-footprints:TSSOP-16_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U8 | PCA9539AHF | antmicro-footprints:QFN-24-1EP_4x4mm_P0.5_EP2.1x2.1mm | No supported OOMP component family could be inferred. |
| U9 | TCA9548ARGER | antmicro-footprints:VQFN-24-1EP_3.8x3.8x1.0mm_P0.5mm | No supported OOMP component family could be inferred. |
| U10 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U11 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U12 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U13 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U14 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U15 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U16 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U17 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U18 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U19 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U20 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U21 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U22 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U23 | TPD4E02B04DQA | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | Oscillator_12MHz_ASFLMB | antmicro-footprints:Oscillator_SMD_Abracon_ASFLMB_5x3.2x0.85mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/ict-baseboard)
