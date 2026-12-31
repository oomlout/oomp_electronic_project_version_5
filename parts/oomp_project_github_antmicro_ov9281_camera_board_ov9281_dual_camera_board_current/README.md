# ov9281-dual-camera-board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ov9281_camera_board_ov9281_dual_camera_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ov9281_camera_board_ov9281_dual_camera_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 64 eligible references (46.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 101 other references. The PCB contains 82 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C4, C5, C6, C7, C8, C10, C12, C13, C18, C19, C21, C22, C25, C27, C28, C33, C34, C35, C36, C38 | 20 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| MP5, MP6 | 2 | [`mechanical_mounting_hole_1_5_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R13, R21 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R18 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R19 | 1 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C14 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C15 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C16 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C17 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C20 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C23 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C24 | C_1u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C29 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C30 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C31 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C32 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C37 | C_100n_6V3_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| J3 | Conn_FFC_WE_68715014522_TWO-SIDES | antmicro-footprints:Conn_FFC_WE_68715014x22_ALT | Component family was inferred, but package size was not. |
| L1 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| L2 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| L3 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| L4 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| L5 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| L6 | MLP2012S3R3MT | antmicro-footprints:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| MP1 | Spacer_H3mm_9774030243R | antmicro-footprints:Spacer_Drill3mm_H3mm_9774030243R | No supported OOMP component family could be inferred. |
| MP2 | Spacer_H3mm_9774030243R | antmicro-footprints:Spacer_Drill3mm_H3mm_9774030243R | No supported OOMP component family could be inferred. |
| MP3 | Spacer_H3mm_9774030243R | antmicro-footprints:Spacer_Drill3mm_H3mm_9774030243R | No supported OOMP component family could be inferred. |
| MP4 | Spacer_H3mm_9774030243R | antmicro-footprints:Spacer_Drill3mm_H3mm_9774030243R | No supported OOMP component family could be inferred. |
| Q1 | BSS138AKA | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| U1 | ImageSensor_OV9281 | antmicro-footprints:OV9281 | No supported OOMP component family could be inferred. |
| U2 | ImageSensor_OV9281 | antmicro-footprints:OV9281 | No supported OOMP component family could be inferred. |
| U3 | NTS0104BQ | antmicro-footprints:DHVQFN-14-1EP_2.5x3mm | No supported OOMP component family could be inferred. |
| U4 | NTB0104BQ | antmicro-footprints:DHVQFN-14-1EP_2.5x3mm | No supported OOMP component family could be inferred. |
| U5 | TLV73318PDBVT | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U6 | TLV73312PDBVT | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U7 | TLV73328PDBVT | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| Y1 | 7C-24.000MBB-T | antmicro-footprints:Oscillator_SMD_TXC_7C_5x3.2x1.2mm | No supported OOMP component family could be inferred. |
| Y2 | 7C-24.000MBB-T | antmicro-footprints:Oscillator_SMD_TXC_7C_5x3.2x1.2mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/ov9281-camera-board)
