# pmod-i3c-driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_pmod_i3c_driver_pmod_i3c_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_pmod_i3c_driver_pmod_i3c_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **36 of 68 eligible references (52.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 77 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C7, C8, C9 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1, L2 | 2 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R10, R19, R20, R24, R30 | 9 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R9, R15, R16, R21, R25 | 5 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R11, R12, R17, R18, R22, R23, R29 | 7 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R26, R27 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | C_100n_16V_X7R_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V, X7R. |
| F1 | F_20mA_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| F2 | F_20mA_0603 | antmicro-footprints:F_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | PinSocket_2x12_P2.54mm_Drill1.04mm_Horizontal | antmicro-footprints:PinSocket_2x12_P2.54mm_Drill1.04mm_Horizontal | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| J3 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | antmicro-footprints:Conn_JST_SH_1x4_SM04B-SRSS-TB-LF-SN | Component family was inferred, but package size was not. |
| J4 | USB-C_CUI_UJC-HP-3-SMT-TR | antmicro-footprints:USB-C_Receptacle_CUI_UJC-HP-3-SMT-TR | Component family was inferred, but package size was not. |
| J5 | PinHeader_1x3_P2.54mm_Drill1.1mm | antmicro-footprints:PinHeader_1x3_P2.54mm_Drill1.1mm | Component family was inferred, but package size was not. |
| J6 | PinHeader_1x3_P2.54mm_Drill1.1mm_Horizontal | antmicro-footprints:PinHeader_1x3_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| MP1 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| Q1 | DMC31D5UDJ | antmicro-footprints:SOT-963 | Component family was inferred, but package size was not. |
| Q2 | DMC31D5UDJ | antmicro-footprints:SOT-963 | Component family was inferred, but package size was not. |
| Q3 | DMC2400UV-7 | antmicro-footprints:SOT-563 | Component family was inferred, but package size was not. |
| Q4 | DMC2400UV-7 | antmicro-footprints:SOT-563 | Component family was inferred, but package size was not. |
| Q5 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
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
| U1 | TPS7A0518P_SOT23-5 | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | SN74LVC1G240_SC70 | antmicro-footprints:SOT-353 | No supported OOMP component family could be inferred. |
| U3 | SN74LVC1G240_SC70 | antmicro-footprints:SOT-353 | No supported OOMP component family could be inferred. |
| U4 | TLV70033_SC70 | antmicro-footprints:SC-70-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/pmod-i3c-driver)
