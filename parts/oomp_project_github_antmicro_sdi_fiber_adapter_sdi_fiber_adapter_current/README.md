# sdi-fiber-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_sdi_fiber_adapter_sdi_fiber_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_sdi_fiber_adapter_sdi_fiber_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **38 of 144 eligible references (26.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 184 other references. The PCB contains 212 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C6, C7, C13, C14, C16, C18 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C9, C10, C11, C17, C19, C20, C30, C49, C58, C59, C60, C61, C62 | 13 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4, D5, D6, D7, D9, D11 | 9 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R40, R42 | 2 | [`electronic_resistor_0402_4020_ohm`](https://oom.lt/electronic_resistor_0402_4020_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R43, R44 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R47 | 1 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R48, R49 | 2 | [`electronic_resistor_0402_1200_ohm`](https://oom.lt/electronic_resistor_0402_1200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R50 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R61, R80 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C2 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C3 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C4 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C12 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C15 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C21 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C22 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C25 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C26 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C29 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C31 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C32 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C33 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C34 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C35 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C36 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C37 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C38 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C39 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C40 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C41 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C42 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C43 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C44 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C45 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C46 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C47 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C48 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C54 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C55 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| C56 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C57 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C63 | C_10u_10V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 10V. |
| D8 | PESD5Z5.0F | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| J1 | Conn_BNC_031-70526-21 | antmicro-footprints:Conn_BNC_031-70526-21 | Component family was inferred, but package size was not. |
| J2 | Conn_BNC_031-70526-21 | antmicro-footprints:Conn_BNC_031-70526-21 | Component family was inferred, but package size was not. |
| J3 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J4 | Bel-Fuse_SFP+_Cage_SS-79100-001 | antmicro-footprints:Conn_Bel-Fuse_SFP+_Cage_SS-79100-001 | Component family was inferred, but package size was not. |
| J5 | PinHeader_1x12_P2.54m_Drill1.1mm | antmicro-footprints:PinHeader_1x12_P2.54mm_Drill1.1mm | Component family was inferred, but package size was not. |
| J7 | Bel-Fuse_SFP+_1x20_SS-79100-004 | antmicro-footprints:Conn_Bel-Fuse_SFP+_1x20_SS-79100-004 | Component family was inferred, but package size was not. |
| L1 | L_1u_1.8A_0603 | antmicro-footprints:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| L2 | L_1u_1.8A_0603 | antmicro-footprints:L_0603_1608Metric | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad4.5mm_Drill2.7mm | antmicro-footprints:MP_Pad4.5mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad4.5mm_Drill2.7mm | antmicro-footprints:MP_Pad4.5mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad4.5mm_Drill2.7mm | antmicro-footprints:MP_Pad4.5mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad4.5mm_Drill2.7mm | antmicro-footprints:MP_Pad4.5mm_Drill2.7mm | No supported OOMP component family could be inferred. |
| Q1 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q2 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q3 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q4 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q5 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q6 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R24 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_75R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_4k22_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R41 | R_6k98_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R45 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R46 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R53 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R55 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R56 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R57 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R58 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R59 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R62 | R_330R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_2k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_2k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R65 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R68 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R76 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R85 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R86 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R87 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| U1 | LMH0397 | antmicro-footprints:QFN-32-1EP_5x5mm | No supported OOMP component family could be inferred. |
| U2 | LMH0397 | antmicro-footprints:QFN-32-1EP_5x5mm | No supported OOMP component family could be inferred. |
| U3 | TPD4E05U06QDQARQ1 | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U4 | TPS73801 | antmicro-footprints:SOT-223-6 | No supported OOMP component family could be inferred. |
| U5 | TPS73801 | antmicro-footprints:SOT-223-6 | No supported OOMP component family could be inferred. |
| U6 | AP22615A_TSOT26 | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U9 | TPD4E05U06QDQARQ1 | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U10 | TPD4E05U06QDQARQ1 | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |
| U11 | NTS0102_XSON | antmicro-footprints:XSON-8_1x1.95mm_P0.5mm | No supported OOMP component family could be inferred. |
| U12 | TPD4E05U06QDQARQ1 | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/sdi-fiber-adapter)
