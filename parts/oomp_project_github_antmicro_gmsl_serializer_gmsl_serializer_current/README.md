# gmsl-serializer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_gmsl_serializer_gmsl_serializer_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_gmsl_serializer_gmsl_serializer_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **29 of 111 eligible references (26.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 94 other references. The PCB contains 118 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C10, C20, C22, C24, C31 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C11, C23, C27, C28, C29, C32 | 6 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C18, C25, C26, C33 | 4 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D5, D6, D8, D9, D11 | 5 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R35, R39 | 3 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R16, R17 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R28 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R34, R38 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R46 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C2 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C3 | C_220n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C4 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C5 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C6 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C7 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C8 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C14 | C_1u_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C15 | C_1u_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C16 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C17 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C19 | C_10u_25V_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 25V. |
| C21 | C_220n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C30 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C34 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C35 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| D1 | PESD4USB5U-TTS | antmicro-footprints:DFN-10_2.5x1mm | Component family was inferred, but package size was not. |
| D2 | AXGD10402KR | antmicro-footprints:D_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| D3 | PESD4USB5U-TTS | antmicro-footprints:DFN-10_2.5x1mm | Component family was inferred, but package size was not. |
| D4 | PESD4USB5U-TTS | antmicro-footprints:DFN-10_2.5x1mm | Component family was inferred, but package size was not. |
| J1 | Conn_FFC_WE_68715014022 | antmicro-footprints:Conn_FFC_WE_68715014x22 | Component family was inferred, but package size was not. |
| J2 | Conn_FAKRA_59S2AQ-40MT5-Z_1 | antmicro-footprints:Conn_FAKRA_59S2AQ-40MT5-Z_1 | Component family was inferred, but package size was not. |
| L1 | L_3u3_3.1A_Bourns-SRP3212A | antmicro-footprints:L_Bourns-SRP3212A | No supported OOMP component family could be inferred. |
| L2 | L_1u_2.6A_0806 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L3 | L_22u_1.12A_Coilcraft-MSS6132T | antmicro-footprints:L_Coilcraft-MSS6132T | No supported OOMP component family could be inferred. |
| L4 | L_6u8_1A_Coilcraft-1210POC | antmicro-footprints:L_Coilcraft-1210POC | No supported OOMP component family could be inferred. |
| L5 | L_470n_1A_Coilcraft-PFL1609 | antmicro-footprints:L_Coilcraft-PFL1609 | No supported OOMP component family could be inferred. |
| L6 | L_470n_1A_Coilcraft-PFL1609 | antmicro-footprints:L_Coilcraft-PFL1609 | No supported OOMP component family could be inferred. |
| L7 | L_3u3_3.1A_Bourns-SRP3212A | antmicro-footprints:L_Bourns-SRP3212A | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad6mm_Drill3mm | antmicro-footprints:MP_Pad6mm_Drill3mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad6mm_Drill3mm | antmicro-footprints:MP_Pad6mm_Drill3mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad6mm_Drill3mm | antmicro-footprints:MP_Pad6mm_Drill3mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad6mm_Drill3mm | antmicro-footprints:MP_Pad6mm_Drill3mm | No supported OOMP component family could be inferred. |
| Q1 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q3 | DMG1012T-7 | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| R1 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_12k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R3 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_52k3_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R10 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_12k4_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R13 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R14 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R19 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R20 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R23 | R_402R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R24 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R25 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R27 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R29 | R_51R_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R32 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_31k6_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R40 | R_1k65_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R41 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R42 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R44 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R45 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| TP1 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP4 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP5 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP6 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP7 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP8 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| TP9 | TP_1.5mm_SMD | antmicro-footprints:TP_SMD_1.5mm | No supported OOMP component family could be inferred. |
| U1 | AP62301_TSOT | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U2 | AP62301_TSOT | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U3 | AP62301_TSOT | antmicro-footprints:TSOT23-6 | No supported OOMP component family could be inferred. |
| U5 | TLV73312PDBVT | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| U6 | MAX96717GTJ_VY+ | antmicro-footprints:TQFN-32-1EP_5x5mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | Resonator_25MHz_ABM8G | antmicro-footprints:Resonator_SMD_Abracon_ABM8G_3.2x2.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/gmsl-serializer)
