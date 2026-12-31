# jetson-agx-csi-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_jetson_agx_csi_adapter_jetson_agx_csi_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_jetson_agx_csi_adapter_jetson_agx_csi_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **29 of 81 eligible references (35.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 73 other references. The PCB contains 100 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5, C6, C7 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R13, R14, R15, R16, R24, R25, R26, R27 | 9 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R18, R19, R20, R21, R28, R29, R30, R31 | 8 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R34, R35 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_1u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C2 | C_1u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C3 | C_1u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C4 | C_1u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C8 | C_220u_1206_6V3 | antmicro-footprints:C_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| C11 | C_100n_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C12 | C_220u_1206_6V3 | antmicro-footprints:C_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| D5 | PUSB3F96X_PASS | antmicro-footprints:Nexperia_DFN-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D6 | PUSB3F96X_PASS | antmicro-footprints:Nexperia_DFN-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D7 | PUSB3F96X_PASS | antmicro-footprints:Nexperia_DFN-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D8 | B340A-13-F | antmicro-footprints:D_SMA | Component family was inferred, but package size was not. |
| F1 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F2 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F3 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F4 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F5 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F6 | F_1.25A_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | Plug_Samtec_QTH_2x60_QTH-060-03-L-D-A | antmicro-footprints:Conn_Plug_Samtec_QTH_2x60_QTH-060-03-L-D-A | Component family was inferred, but package size was not. |
| J2 | Conn_FFC_WE_68715014522 | antmicro-footprints:Conn_FFC_WE_68715014x22 | Component family was inferred, but package size was not. |
| J3 | Conn_FFC_WE_68715014022_CUSTOM_FLIPPED | antmicro-footprints:Conn_FFC_WE_68715014x22_CUSTOM_FLIPPED | Component family was inferred, but package size was not. |
| J4 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J5 | JST_SH_1x6_SM06B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x6_SM06B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J6 | JST_SH_1x9_SM09B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x9_SM09B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| L1 | L_8u2_4A_2525 | antmicro-footprints:L_2525_6363Metric | No supported OOMP component family could be inferred. |
| MP1 | MP_NPTH_Drill3.5mm | antmicro-footprints:MP_NPTH_Drill3.5mm | Component family was inferred, but package size was not. |
| MP2 | MP_NPTH_Drill3.5mm | antmicro-footprints:MP_NPTH_Drill3.5mm | Component family was inferred, but package size was not. |
| Q1 | BSS138AKA | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| R1 | R_0R_0805 | antmicro-footprints:R_0805_2012Metric | Review the reported pin or net disagreement. |
| R2 | R_0R_0805 | antmicro-footprints:R_0805_2012Metric | Review the reported pin or net disagreement. |
| R3 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_470R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_200R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_470R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R10 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_0R_0805 | antmicro-footprints:R_0805_2012Metric | Review the reported pin or net disagreement. |
| R23 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R40 | R_2R_0603 | antmicro-footprints:R_0603_1608Metric | Review the reported pin or net disagreement. |
| R41 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R42 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| U1 | PCA9547_VQFN | antmicro-footprints:VQFN-24-1EP_3.8x3.8x1.0mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | NTS0102_TSSOP | antmicro-footprints:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | MAX1708EEE+ | antmicro-footprints:QSOP-16_3.9x4.9mm_P0.635mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/jetson-agx-csi-adapter)
