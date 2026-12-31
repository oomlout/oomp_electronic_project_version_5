# oculink-to-pcie-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_oculink_pcie_adapter_oculink_to_pcie_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_oculink_pcie_adapter_oculink_to_pcie_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 140 eligible references (9.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 132 other references. The PCB contains 165 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C12 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1, F2 | 2 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`mechanical_mounting_hole_1_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R27, R36 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R14, R42 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R35 | 1 | [`electronic_resistor_0402_68000_ohm`](https://oom.lt/electronic_resistor_0402_68000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C2 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C3 | C_Pol_100u_10V_KEMET-T520-B | antmicro-footprints:C_Pol_EIA-B | Component family was inferred, but package size was not. |
| C4 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C5 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C6 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C7 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C8 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C9 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C10 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C11 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C13 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C14 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C15 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C16 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C17 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C18 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C19 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C20 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C21 | C_4u7_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C22 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C23 | C_33n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C24 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C25 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C26 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C27 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C28 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C29 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| C30 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| C31 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C32 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C33 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C34 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C35 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C36 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C37 | C_10u_0805_35V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 35V. |
| C39 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C40 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C41 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C43 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| C44 | C_Pol_150u_30V_Vishay-T59-EE | antmicro-footprints:C_Pol_Vishay-T59-EE | Component family was inferred, but package size was not. |
| D4 | LED_RGB_PLCC4_ASMB_MTB1_0A3A2 | antmicro-footprints:PLCC4_3.2x2.8mm | Component family was inferred, but package size was not. |
| D5 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D6 | TPD2E2U06_SC70 | antmicro-footprints:SC70-3 | Component family was inferred, but package size was not. |
| D7 | SZSMF4L14AT3G | antmicro-footprints:SOD-123FL | Component family was inferred, but package size was not. |
| D8 | SZSMF4L14AT3G | antmicro-footprints:SOD-123FL | Component family was inferred, but package size was not. |
| D9 | SZSMF4L14AT3G | antmicro-footprints:SOD-123FL | Component family was inferred, but package size was not. |
| D11 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D12 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D13 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D14 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D15 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D21 | ESDA25P35-1U1M | antmicro-footprints:QFN-2L_1.6x1x0.55mm | Component family was inferred, but package size was not. |
| J1 | OCuLink_x4_Amphenol_G14A421211112HR_CUSTOM_device_side | antmicro-footprints:Amphenol_G14A421211112HR | No supported OOMP component family could be inferred. |
| J2 | PCIe_x16_10146070-113Y0LF-vertical | antmicro-footprints:AMPHENOL_10146070-113Y0LF | No supported OOMP component family could be inferred. |
| J3 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J4 | Molex_Nano-Fit_1x2_SMD_1054301202 | antmicro-footprints:Conn_Molex_Nano-Fit_1x2_SMD_1054301202 | Component family was inferred, but package size was not. |
| J5 | Molex_Mini-Fit-Jr_2x4_39-28-8080 | antmicro-footprints:MOLEX_39288080 | No supported OOMP component family could be inferred. |
| L1 | L_1u8_6.8A_WE-MAPI-4020 | antmicro-footprints:L_WE-MAPI-4020 | No supported OOMP component family could be inferred. |
| L2 | L_4u7_14.6A_Abracon-Q8080 | antmicro-footprints:L_Abracon_ASPIAIG-Q8080 | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP5 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| Q1 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q2 | BSS138-7-F | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q3 | BSS138-7-F | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q4 | BSS138-7-F | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q5 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q6 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q7 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q8 | BSS138-7-F | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q9 | BSS138-7-F | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| R3 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_68k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R10 | R_15k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_49k9_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R23 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R25 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R29 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_158k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R34 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_10k_0.1%_0402 | antmicro-footprints:R_0402_1005Metric | Check the additional ratings 0.1%. |
| R40 | R_140k_0.1%_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R46 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R47 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R48 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R49 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R50 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R53 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R54 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_1k5_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| TP1 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP2 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP3 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP4 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP5 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP6 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP7 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP8 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP13 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| TP14 | TP_Pad0.75mm_Drill0.2mm | antmicro-footprints:TP_Pad0.75mm_Drill0.2mm | No supported OOMP component family could be inferred. |
| U1 | TPS56C230 | antmicro-footprints:QFN-20-1EP_3x3mm_P0.45mm | No supported OOMP component family could be inferred. |
| U2 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U3 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U4 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U5 | CYPD3177-24LQXQ | antmicro-footprints:QFN-24-1EP_4x4mm_P0.5mm_EP2.6x2.6mm | No supported OOMP component family could be inferred. |
| U6 | 74AUP2G132 | antmicro-footprints:VSSOP-8_2.3x2mm_P0.5mm | No supported OOMP component family could be inferred. |
| U9 | SIC477ED-T1-GE3 | antmicro-footprints:SIC47XED-T1-GE3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/oculink-pcie-adapter)
