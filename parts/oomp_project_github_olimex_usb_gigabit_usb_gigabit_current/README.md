# HARDWARE/USB-GIGABIT-Rev.D/USB-GIGABIT_Rev_D

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_usb_gigabit_usb_gigabit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_usb_gigabit_usb_gigabit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **31 of 51 eligible references (60.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C10, C11, C14, C15, C16, C18, C19, C20, C21, C22, C24, C25, C26, C27 | 18 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0402_39_pico_farad`](https://oom.lt/electronic_capacitor_0402_39_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_1206_1_nano_farad`](https://oom.lt/electronic_capacitor_1206_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C17 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_10_ohm`](https://oom.lt/electronic_resistor_0805_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R11 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | NA | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| FB1 |  600OHM/2A/UPZ2012E-601-2R0TF/0805 | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| L1 | 2.2uH/NRS3015T2R2MNGH | OLIMEX_RLC-FP:CD32 | No supported OOMP component family could be inferred. |
| LAN1 | TM211Q01FM22(LPJG16402AQNL) | OLIMEX_Connectors-FP:TM211Q01FM22 | No supported OOMP component family could be inferred. |
| R5 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R6 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R8 | 2.49K/1%/0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R10 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R12 | 1.1K/1%/0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| R13 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R14 | NA | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| R15 | 1.1K/1%/0402 | OLIMEX_RLC-FP:R_0402_5MIL_DWS | The exact normalized component is not present in the OOMP parts directory. |
| Sign_Antistatic | Sign_Antistatic | OLIMEX_Signs-FP:Sign_Antistatic | No supported OOMP component family could be inferred. |
| Sign_CE | CE_Sign | OLIMEX_Signs-FP:CE_Sign | No supported OOMP component family could be inferred. |
| Sign_RoHS_1 | Sign_RoHS_1 | OLIMEX_Signs-FP:Sign_RoHS_1 | No supported OOMP component family could be inferred. |
| U2 | NA(93LC46) | OLIMEX_IC-FP:SO-8 | No supported OOMP component family could be inferred. |
| U3 | RTL8153VC-CG | OLIMEX_IC-FP:QFN48-6x6mm-OLIMEX_V2 | No supported OOMP component family could be inferred. |
| U4 | SY8089AAAC | OLIMEX_IC-FP:SOT-23-5 | No supported OOMP component family could be inferred. |
| USB1 | USB1065 | OLIMEX_Connectors-FP:USB3_A_MALE | No supported OOMP component family could be inferred. |
| X1 | 25MHz/20ppm/20pF/4P/3225 | OLIMEX_Crystal-FP:Oscillator-18.432MHz-3.2x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/USB-GIGABIT)
