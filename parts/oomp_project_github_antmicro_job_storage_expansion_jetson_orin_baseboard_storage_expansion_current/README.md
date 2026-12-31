# jetson-orin-baseboard-storage-expansion

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_job_storage_expansion_jetson_orin_baseboard_storage_expansion_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_job_storage_expansion_jetson_orin_baseboard_storage_expansion_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **36 of 83 eligible references (43.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 101 other references. The PCB contains 110 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C15, C18, C31 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C5, C6, C7, C8, C9, C10, C12, C13, C14, C16, C17, C25, C28, C33 | 14 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C19, C20 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D6 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R3, R14, R16, R31, R33, R34 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_12000_ohm`](https://oom.lt/electronic_resistor_0402_12000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| C11 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C21 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C22 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C23 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C24 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C26 | C_10u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C27 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C29 | C_10u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C30 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C32 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| D4 | PESD5Z5_0F | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D5 | PESD5Z5_0F | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D7 | PUSB3F96X_PASS | antmicro-footprints:Nexperia_DFN-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D8 | PUSB3F96X_PASS | antmicro-footprints:Nexperia_DFN-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| H1 | Spacer_H2.5mm_9774025151 | antmicro-footprints:Spacer_Drill3.7mm_H2.5mm_9774025151R | No supported OOMP component family could be inferred. |
| H2 | Spacer_H2.5mm_9774025151 | antmicro-footprints:Spacer_Drill3.7mm_H2.5mm_9774025151R | No supported OOMP component family could be inferred. |
| J1 | Plug_Samtec_ERM8_2x40_ERM8-040-05.0-L-DV-K-TR | antmicro-footprints:Conn_Plug_Samtec_ERM8_2x40_ERM8-040-05.0-L-DV-K-TR | Component family was inferred, but package size was not. |
| J2 | MicroSD_1140084168 | antmicro-footprints:MicroSD_Amphenol_1140084168 | No supported OOMP component family could be inferred. |
| J3 | Bus_M.2_1-2199230-6 | antmicro-footprints:Bus_M.2_Socket_Key_M_TE_1-2199230-6 | No supported OOMP component family could be inferred. |
| J4 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J5 | USB-A_UJ2-AH-4-SMT-TR | antmicro-footprints:USB-A_Receptacle_UJ2-AH-4-SMT-TR | Component family was inferred, but package size was not. |
| MP1 | MP_Pad5.5mm_Drill2.9mm | antmicro-footprints:MP_Pad5.5mm_Drill2.9mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad5.5mm_Drill2.9mm | antmicro-footprints:MP_Pad5.5mm_Drill2.9mm | No supported OOMP component family could be inferred. |
| Q1 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q2 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R5 | R_1M_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R10 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_2k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R24 | R_2k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R25 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| U1 | USB2642_ML | antmicro-footprints:QFN-48-1EP_7x7x0.9mm_P0.5mm_EP5x5mm | No supported OOMP component family could be inferred. |
| U2 | AP22615A_TSOT26 | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U3 | AP22615A_TSOT26 | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U5 | FUSB303B | antmicro-footprints:Texas_X2QFN-12_1.6x1.6mm_P0.4mm | No supported OOMP component family could be inferred. |
| Y2 | Resonator_24MHz_ABM8G | antmicro-footprints:Resonator_SMD_Abracon_ABM8G_3.2x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/job-storage-expansion)
