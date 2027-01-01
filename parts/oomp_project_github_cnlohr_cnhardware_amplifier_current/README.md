# addlepatedarray/amplifier/amplifier

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_amplifier_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_amplifier_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **39 of 72 eligible references (54.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 72 other references. The PCB contains 76 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C19 | 3 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C8, C9, C18 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C7, C12, C13, C14, C15, C16, C17, C22, C23, C24 | 13 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C11, C20, C21 | 4 | [`electronic_capacitor_0402_33_pico_farad`](https://oom.lt/electronic_capacitor_0402_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R6, R7, R12, R13 | 6 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R8, R9, R10, R11, R14, R15 | 8 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | J20-C-V-C-1-SMT-TR-USB-VERTICAL | cnhardware:J20-C-V-C-1-SMT-TR-USB-VERTICAL | Component family was inferred, but package size was not. |
| J2 | RFIND | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J3 | RFINB | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J4 | RFOUTD | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J5 | RFOUTB | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J6 | RFINC | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J7 | RFINA | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J8 | RFOUTC | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J9 | RFOUTA | Connector_Coaxial:SMA_Amphenol_901-144_Vertical | Component family was inferred, but package size was not. |
| J10 | PGM | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| L1 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L4 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L5 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L6 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L7 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| L8 | 100nH | Inductor_SMD:L_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| Q1 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q5 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q6 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q7 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q8 | 2301 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | WL2808E | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | WL2808E | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U3 | CH32V003F4U6 | Package_DFN_QFN:QFN-20-1EP_3x3mm_P0.4mm_EP1.65x1.65mm | No supported OOMP component family could be inferred. |
| U4 | BGB707L7ESD-LNA | cnhardware:TSLP-7-1 | No supported OOMP component family could be inferred. |
| U5 | BGB707L7ESD-LNA | cnhardware:TSLP-7-1 | No supported OOMP component family could be inferred. |
| U6 | BGB707L7ESD-LNA | cnhardware:TSLP-7-1 | No supported OOMP component family could be inferred. |
| U7 | BGB707L7ESD-LNA | cnhardware:TSLP-7-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
