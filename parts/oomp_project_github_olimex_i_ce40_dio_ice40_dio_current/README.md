# ICE40-DIO_Rev_A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_dio_ice40_dio_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_i_ce40_dio_ice40_dio_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 41 eligible references (61.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 47 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C6 | 4 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C8, C9, C10, C11, C12, C13, C14, C15 | 10 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R6, R8, R9, R10, R11 | 7 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | NA(100nF) | OLIMEX_RLC-FP:C_0402_5MIL_DWS | The component value could not be normalized into an OOMP ID. |
| D1 | 1N5819(S4SOD-123) | OLIMEX_Diodes-FP:SOD-123_1C-2A_KA | Component family was inferred, but package size was not. |
| DIR1 | HN1x2(Opened) | OLIMEX_Connectors-FP:HN1x2 | Component family was inferred, but package size was not. |
| DIR2 | HN1x2(Opened) | OLIMEX_Connectors-FP:HN1x2 | Component family was inferred, but package size was not. |
| DIR3 | HN1x2(Opened) | OLIMEX_Connectors-FP:HN1x2 | Component family was inferred, but package size was not. |
| DIR4 | HN1x2(Opened) | OLIMEX_Connectors-FP:HN1x2 | Component family was inferred, but package size was not. |
| EXT1 | BH14S | OLIMEX_Connectors-FP:BH14S | No supported OOMP component family could be inferred. |
| EXT2 | BH20S | OLIMEX_Connectors-FP:BH20S | No supported OOMP component family could be inferred. |
| GPIO_In1 | IDC34R | OLIMEX_Connectors-FP:IDC34R_PCB | No supported OOMP component family could be inferred. |
| GPIO_Out1 | BH34R | OLIMEX_Connectors-FP:BH34R | No supported OOMP component family could be inferred. |
| L1 | FB0805/600R/2A | OLIMEX_RLC-FP:L_0805_5MIL_DWS | No supported OOMP component family could be inferred. |
| U1 | MCP47A1T-A0E/LT(SC70-6) | OLIMEX_IC-FP:SC70-6_Pitch-0.65_2.00x2.10x1.00mm | No supported OOMP component family could be inferred. |
| U2 | 74ALVC164245DL(SSOP48) | OLIMEX_IC-FP:SSOP48_Pitch-0.635_16.00x10.40x2.80mm | No supported OOMP component family could be inferred. |
| U3 | 74ALVC164245DL(SSOP48) | OLIMEX_IC-FP:SSOP48_Pitch-0.635_16.00x10.40x2.80mm | No supported OOMP component family could be inferred. |
| UEXT1 | BH10S | OLIMEX_Connectors-FP:BH10S | No supported OOMP component family could be inferred. |
| VR1 | MCP1825-ADJE/DC(SOT-223-5) | OLIMEX_Regulators-FP:SOT-223-5_Pitch-1.27_6.50x7.00x1.80 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/iCE40-DIO)
