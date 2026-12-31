# lpddr5-testbed

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_lpddr5_testbed_lpddr5_testbed_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_lpddr5_testbed_lpddr5_testbed_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **48 of 149 eligible references (32.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 100 other references. The PCB contains 163 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C7, C8, C9, C35, C36, C37, C38, C39, C40, C41, C42, C43, C44, C45, C46, C47, C48, C49, C50, C51, C52, C53, C54, C55, C56, C57, C58, C59, C60, C61, C62, C63, C64, C65, C66, C67, C68, C69, C70, C76, C77 | 41 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D2 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R42 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R50 | 1 | [`electronic_resistor_0402_3900_ohm`](https://oom.lt/electronic_resistor_0402_3900_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R69 | 1 | [`electronic_resistor_0402_240_ohm`](https://oom.lt/electronic_resistor_0402_240_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C11 | C_22u_25V_0805 | antmicro-footprints:C_0805_2012Metric | Check the additional ratings 25V. |
| C14 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C15 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C16 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C17 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C18 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C19 | C_22u_0603 | antmicro-footprints:C_0603_1608Metric | Review the reported pin or net disagreement. |
| C20 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C21 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| D1 | PTVS48VS1UR | antmicro-footprints:D_SOD-123F | Component family was inferred, but package size was not. |
| J1 | PCB-Edge_SODIMM_2x131_LPDDR5_Testbed | lpddr5-testbed-footprints:Edge_Conn_Bus_DDR5_SODIMM | Component family was inferred, but package size was not. |
| J3 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| POT1 | TC33X-2-203E | antmicro-footprints:Trimpot_3.8mmx3.6mm_TC33X-2-103E | No supported OOMP component family could be inferred. |
| Q2 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R3 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R5 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R7 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R8 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R9 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R10 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R11 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R14 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R19 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R20 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R22 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R23 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R24 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R25 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R27 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R31 | R_25k5_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R32 | R_25k5_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R33 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_49k9_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R35 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_200k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_130k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R39 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R40 | R_120k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R41 | R_25k5_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R43 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R44 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R45 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R46 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R48 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R49 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_3k9_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R53 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R55 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R57 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R58 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R59 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R61 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R62 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R63 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R64 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R65 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R66 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R67 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R68 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R70 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R72 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R73 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R75 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R76 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R77 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R78 | R_4x100R_0402_array | antmicro-footprints:R_Array_4x0402_Panasonic_EXB28V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R79 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R80 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R81 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R82 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R83 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R84 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R85 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R86 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R89 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R91 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R92 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R93 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R94 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R95 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R96 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| TP2 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | MT62F1G32D4DR-031 | antmicro-footprints:BGA-315_12.4x15mm_Layout15x21_P0.8x0.7mm | No supported OOMP component family could be inferred. |
| U7 | AT24CS01_SOT23 | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U8 | MPM54304GMN-0001 | antmicro-footprints:LGA-33_7x7mm_P0.65mm | No supported OOMP component family could be inferred. |
| U9 | LT3033EUDC_QFN | antmicro-footprints:QFN-20-4EP_3x4x0.75mm_P0.5mm_Layout4x6_LT3033 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/lpddr5-testbed)
