# kicad/arduino_nanoPB/arduino_nanoPB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_arduino_nano_pb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_arduino_nano_pb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 42 eligible references (33.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_1206_yellow`](https://oom.lt/electronic_led_1206_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_20_ohm`](https://oom.lt/electronic_resistor_0805_20_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R8, R9 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C3 | 1u | Capacitors_Tantalum_SMD.pretty:TantalC_SizeA_EIA-3216_Wave | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 0.1m | Capacitors_SMD.pretty:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| D5 | MBR120 | Diodes_SMD.pretty:SOD-123 | Component family was inferred, but package size was not. |
| D6 | MBR120 | Diodes_SMD.pretty:SOD-123 | Component family was inferred, but package size was not. |
| J1 | USB_B_Micro | Connect.pretty:USB_Micro-B | No supported OOMP component family could be inferred. |
| L1 | L | Choke_SMD.pretty:Choke_SMD_1206_Standard | No supported OOMP component family could be inferred. |
| P1 | Digital | Pin_Headers.pretty:Pin_Header_Straight_1x17 | No supported OOMP component family could be inferred. |
| P2 | Analog | Pin_Headers.pretty:Pin_Header_Straight_1x17 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P4 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P5 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P6 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P7 | CONN_6 | Pin_Headers.pretty:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| SW1 | SW_PUSH | modules:3x6x2.5mm_tact_switch | No supported OOMP component family could be inferred. |
| TH1 | CG0603MLC-05E | Resistors_SMD.pretty:R_0603_HandSoldering | No supported OOMP component family could be inferred. |
| TH2 | CG0603MLC-05E | Resistors_SMD.pretty:R_0603_HandSoldering | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328PB-AU | Housings_QFP.pretty:TQFP-32_7x7mm_Pitch0.8mm | No supported OOMP component family could be inferred. |
| U2 | CP2102N-A01-GQFN28 | Housings_DFN_QFN.pretty:QFN-28-1EP_5x5mm_Pitch0.5mm | Component family was inferred, but package size was not. |
| U3 | AP1117-50 | modules:AB2_SOT223 | No supported OOMP component family could be inferred. |
| U4 | AP1117-33 | modules:AB2_SOT223 | No supported OOMP component family could be inferred. |
| Y1 | Resonator | modules:MURATA_CSTCE_V53 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tomaskovacik/hw)
