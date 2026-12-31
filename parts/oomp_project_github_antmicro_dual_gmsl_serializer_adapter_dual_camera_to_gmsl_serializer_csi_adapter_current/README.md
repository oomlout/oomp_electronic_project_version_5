# dual-camera-to-gmsl-serializer-csi-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_dual_gmsl_serializer_adapter_dual_camera_to_gmsl_serializer_csi_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_dual_gmsl_serializer_adapter_dual_camera_to_gmsl_serializer_csi_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **31 of 99 eligible references (31.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 93 other references. The PCB contains 129 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0402_220_nano_farad`](https://oom.lt/electronic_capacitor_0402_220_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C5, C6, C12, C22, C23, C24 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4, D5, D6 | 6 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R41 | 3 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R2, R4, R42 | 3 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R6, R16, R28, R29, R38, R39, R45 | 7 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R23, R47, R48 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R43, R44 | 2 | [`electronic_resistor_0402_12000_ohm`](https://oom.lt/electronic_resistor_0402_12000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C3 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C4 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C7 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C8 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C9 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C10 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C11 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C13 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C14 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C15 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C16 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C17 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C18 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C19 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C20 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C21 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| D7 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| D8 | ESD9X5.0ST5G | antmicro-footprints:SOD-923 | Component family was inferred, but package size was not. |
| H1 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| H2 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| H3 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| H4 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| H5 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| H6 | Spacer_Drill3.7mm_H6mm_9774060151R | antmicro-footprints:Spacer_Drill3.7mm_H6mm_9774060151R | No supported OOMP component family could be inferred. |
| J1 | Conn_FFC_WE_68715014022 | antmicro-footprints:Conn_FFC_WE_68715014x22 | Component family was inferred, but package size was not. |
| J2 | Conn_FFC_WE_68715014022 | antmicro-footprints:Conn_FFC_WE_68715014x22 | Component family was inferred, but package size was not. |
| J3 | Conn_FFC_WE_68715014022 | antmicro-footprints:Conn_FFC_WE_68715014x22 | Component family was inferred, but package size was not. |
| J4 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J5 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| L1 | L_3u3_3.1A_Bourns-SRP3212A | antmicro-footprints:L_Bourns-SRP3212A | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad3.3mm_Drill2.5mm | antmicro-footprints:MP_Pad3.3mm_Drill2.5mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad3.3mm_Drill2.5mm | antmicro-footprints:MP_Pad3.3mm_Drill2.5mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad3.3mm_Drill2.5mm | antmicro-footprints:MP_Pad3.3mm_Drill2.5mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad3.3mm_Drill2.5mm | antmicro-footprints:MP_Pad3.3mm_Drill2.5mm | No supported OOMP component family could be inferred. |
| R22 | R_31k6_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R40 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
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
| U1 | TPS2117DRLR | antmicro-footprints:SOT-583 | No supported OOMP component family could be inferred. |
| U2 | TPS2117DRLR | antmicro-footprints:SOT-583 | No supported OOMP component family could be inferred. |
| U3 | AP62301_TSOT | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/dual-gmsl-serializer-adapter)
