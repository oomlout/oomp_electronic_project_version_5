# jetson-agx-thor-baseboard-pcie-x1-interposer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_agx_thor_baseboard_pcie_interposer_jetson_agx_thor_baseboard_pcie_x1_interposer_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_agx_thor_baseboard_pcie_interposer_jetson_agx_thor_baseboard_pcie_x1_interposer_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **34 of 104 eligible references (32.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 114 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_220_nano_farad`](https://oom.lt/electronic_capacitor_0402_220_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C5, C7, C9, C11, C13, C15, C17 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C6, C12, C14, C16, C18 | 5 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4, D5, D6 | 6 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R6, R7 | 5 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R8, R13 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0402_4_7_ohm`](https://oom.lt/electronic_resistor_0402_4_7_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R11, R12, R14 | 3 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R15 | 1 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R19 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C4 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C8 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C10 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C19 | C_Pol_330u_35V_Panasonic_FT_F_D8mm_H10.2mm | antmicro-footprints:C_Pol_Panasonic-F-D8mm-H10.2mm | Component family was inferred, but package size was not. |
| C20 | C_Pol_330u_35V_Panasonic_FT_F_D8mm_H10.2mm | antmicro-footprints:C_Pol_Panasonic-F-D8mm-H10.2mm | Component family was inferred, but package size was not. |
| C21 | C_Pol_330u_35V_Panasonic_FT_F_D8mm_H10.2mm | antmicro-footprints:C_Pol_Panasonic-F-D8mm-H10.2mm | Component family was inferred, but package size was not. |
| C22 | C_Pol_330u_35V_Panasonic_FT_F_D8mm_H10.2mm | antmicro-footprints:C_Pol_Panasonic-F-D8mm-H10.2mm | Component family was inferred, but package size was not. |
| C23 | C_4u7_0805_50V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 50V. |
| C24 | C_1n_1206 | antmicro-footprints:C_1206_3216Metric | Review the reported pin or net disagreement. |
| C25 | C_4u7_0805_50V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 50V. |
| C26 | C_4u7_0805_50V | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 50V. |
| C29 | C_Pol_100u_100V_Vishay-150-CRZ-1213-D12.5mm-H13mm | antmicro-footprints:C_Pol_Vishay-1213-D12.5mm-H13mm | Component family was inferred, but package size was not. |
| C30 | C_Pol_100u_100V_Vishay-150-CRZ-1213-D12.5mm-H13mm | antmicro-footprints:C_Pol_Vishay-1213-D12.5mm-H13mm | Component family was inferred, but package size was not. |
| C31 | C_Pol_100u_100V_Vishay-150-CRZ-1213-D12.5mm-H13mm | antmicro-footprints:C_Pol_Vishay-1213-D12.5mm-H13mm | Component family was inferred, but package size was not. |
| D7 | PTVS26VS1UR,115 | antmicro-footprints:D_SOD-123 | Component family was inferred, but package size was not. |
| H1 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H2 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H3 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H4 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H5 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H6 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| H7 | Spacer_Drill3.7mm_H2mm_9774020951R | antmicro-footprints:Spacer_Drill3.7mm_H2mm_9774020951R | No supported OOMP component family could be inferred. |
| J1 | ASP-184329-01_CUSTOM | antmicro-footprints:ASP-184329-01 | No supported OOMP component family could be inferred. |
| J2 | PCB-Edge_PCIexpress_x1 | antmicro-footprints:PCB-Edge_PCIexpress_x1 | No supported OOMP component family could be inferred. |
| J3 | Socket_Samtec_UMPS_1x6_UMPS-06-07.5-L-V-S-W-TR | antmicro-footprints:Conn_Socket_Samtec_UMPS_1x6_UMPS-06-07.5-L-V-S-W-TR | Component family was inferred, but package size was not. |
| J4 | Molex_Mini-Fit-Jr_2x4_0455860005 | antmicro-footprints:Molex_Mini-Fit-Jr_2x4_0455860005 | No supported OOMP component family could be inferred. |
| MP8 | MP_Pad5.4mm_Drill2.7mm | antmicro-footprints:MP_Pad5.4mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP9 | MP_Pad5.4mm_Drill2.7mm | antmicro-footprints:MP_Pad5.4mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| Q1 | SISS05DN-T1-GE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q2 | SISS05DN-T1-GE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q3 | BSS123 | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| R17 | R_470k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| REF** | MP_NPTH_Drill1.45mm | antmicro-footprints:MP_NPTH_Drill1.45mm | Component family was inferred, but package size was not. |
| T1 | Choke_TCK-086 | antmicro-footprints:Choke_TCK-086 | No supported OOMP component family could be inferred. |
| TP1 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP4 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP5 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP6 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP7 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP8 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP9 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP10 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP11 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP12 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP13 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP14 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP15 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP16 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP17 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP18 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP19 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP20 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP21 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP22 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP23 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP24 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP25 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP26 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP27 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP28 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP29 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP30 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP31 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP32 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| U1 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U2 | NTS0102_TSSOP | antmicro-footprints:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | TEP160-2415WIR | antmicro-footprints:CONV_TEP160-2415WIR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/agx-thor-baseboard-pcie-interposer)
