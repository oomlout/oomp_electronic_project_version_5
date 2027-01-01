# base/compute

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hstarmans_firestarter_compute_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hstarmans_firestarter_compute_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **71 of 124 eligible references (57.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 131 other references. The PCB contains 125 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C8, C9, C10, C11, C13, C15, C16, C17, C19, C20, C21, C23, C27, C28, C29, C30, C40, C41, C45, C46, C47, C49, C50, C51, C53, C54, C55 | 31 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C6, C12, C14, C18, C22, C24, C25, C31, C33, C35, C37, C38, C39, C48, C52, C57 | 18 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C32, C34, C36 | 3 | [`electronic_capacitor_0805_22_nano_farad`](https://oom.lt/electronic_capacitor_0805_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C56 | 1 | [`electronic_capacitor_0805_100_pico_farad`](https://oom.lt/electronic_capacitor_0805_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R21, R26, R28, R29, R30, R31 | 12 | [`electronic_resistor_0805_5100_ohm`](https://oom.lt/electronic_resistor_0805_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0805_1500_ohm`](https://oom.lt/electronic_resistor_0805_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R22, R23 | 3 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C26 | 470uF | Capacitor_SMD:CP_Elec_10x10.5 | Component family was inferred, but package size was not. |
| C42 | 100uF | Capacitor_SMD:CP_Elec_6.3x7.7 | Component family was inferred, but package size was not. |
| C43 | 100uF | Capacitor_SMD:CP_Elec_6.3x7.7 | Component family was inferred, but package size was not. |
| C44 | 100uF | Capacitor_SMD:CP_Elec_6.3x7.7 | Component family was inferred, but package size was not. |
| D1 | D_Zener | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | LED_ABGR | footprints:LED_Cree-PLCC4_2x2mm_CW | Component family was inferred, but package size was not. |
| D4 | D_TVS | Diode_SMD:D_SMB | Component family was inferred, but package size was not. |
| D5 | SS24FL | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| D6 | D_Schottky | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| D7 | SS24FL | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| D8 | SS24FL | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| F2 | 24V 3.0A | footprints:Fuse_2920_7451Metric | Component family was inferred, but package size was not. |
| FB1 | 600R / 1.5A @ 100MHz | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FL1 | 0603USB-951 | footprints:L_CommonModeChoke_Coilcraft_0603USB | No supported OOMP component family could be inferred. |
| H1 | MountingHole | MountingHole:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| H4 | MountingHole | MountingHole:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| IC1 | TMC2209-LA-T | footprints:QFN50P500X500X90-29N-D | No supported OOMP component family could be inferred. |
| IC2 | TMC2209-LA-T | footprints:QFN50P500X500X90-29N-D | No supported OOMP component family could be inferred. |
| IC3 | TMC2209-LA-T | footprints:QFN50P500X500X90-29N-D | No supported OOMP component family could be inferred. |
| IC4 | DMP6023LSS-13 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| J1 | USB_C_Receptacle_USB2.0_16P | footprints:USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal | Component family was inferred, but package size was not. |
| J2 | FH12A-24S-0.5SH | Connector_FFC-FPC:Hirose_FH12-24S-0.5SH_1x24-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | 2-84952-0 | footprints:2-84952-0 | Component family was inferred, but package size was not. |
| J4 | DC_Jack_5.5x2.5 | Connector_BarrelJack:BarrelJack_CUI_PJ-079BH_Horizontal | No supported OOMP component family could be inferred. |
| J9 | spindle | footprints:JST_VH_B2P-VH_1x02_P3.96mm_Vertical | Component family was inferred, but package size was not. |
| J13 | fan | footprints:JST_B2B-XH-A_LF__SN_ | Component family was inferred, but package size was not. |
| JX1 | Motor | footprints:JST_XH_S4B-XH-SM4-TB_1x04-1MP_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| JY1 | Motor | footprints:JST_XH_S4B-XH-SM4-TB_1x04-1MP_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| JZ1 | Motor | footprints:JST_XH_S4B-XH-SM4-TB_1x04-1MP_P2.50mm_Horizontal | Component family was inferred, but package size was not. |
| L1 | 10uH | Inductor_SMD:L_Bourns_SRP5030T | Component family was inferred, but package size was not. |
| L2 | 10uH | Inductor_SMD:L_Bourns_SRP5030T | Component family was inferred, but package size was not. |
| Q1 | Q_NMOS_GDS_spindle | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| Q2 | Q_NMOS_GSD_fan | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R13 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R14 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R18 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R19 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R20 | 0.11 | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R27 | 71.5K | Resistor_SMD:R_0805_2012Metric | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SW_Push_Open | footprints:SKRPABE010 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push_Open | footprints:SKRPABE010 | No supported OOMP component family could be inferred. |
| U1 | MCP1700T-1202ETT | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U2 | ESP32-S3-WROOM-2 | footprints:ESP32-S3-WROOM-2 | No supported OOMP component family could be inferred. |
| U3 | LM1117MPX-5.0/NOPB | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U4 | MCP1700-1502 | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U5 | ICE40UP5K-SG48ITR-FPGA_Lattice | footprints:QFN-48-1EP_7x7mm_P0.5mm_EP5.6x5.6mm | No supported OOMP component family could be inferred. |
| U6 | MCP1700T-2802E | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U7 | USBLC6-2SC6 | Package_TO_SOT_SMD:SOT-23-6 | No supported OOMP component family could be inferred. |
| U8 | AP63203WU-7 | Package_TO_SOT_SMD:TSOT-23-6 | No supported OOMP component family could be inferred. |
| U9 | ~ | Package_TO_SOT_SMD:TSOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/hstarmans/firestarter)
