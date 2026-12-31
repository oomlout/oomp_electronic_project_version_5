# HB-UNI-644/HB-UNI-644

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_644_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_644_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **32 of 65 eligible references (49.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 71 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C14, C17, C20, C21 | 10 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0805_22_pico_farad`](https://oom.lt/electronic_capacitor_0805_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C12, C13, C16, C18, C19 | 6 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7, R8, R9, R10 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6, R11, R12 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_470000_ohm`](https://oom.lt/electronic_resistor_0805_470000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | AA | Homebrew:BATTERY_HOLDER_GOOBAY_AA | No supported OOMP component family could be inferred. |
| BT2 | AA | Homebrew:BATTERY_HOLDER_GOOBAY_AA | No supported OOMP component family could be inferred. |
| C10 | 33uF | Capacitors_SMD:C_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 1000uF | Capacitors_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| D1 | LED_Dual | LEDs:LED_D3.0mm-3 | Component family was inferred, but package size was not. |
| D2 | ZMM16 | Diodes_SMD:D_MiniMELF_Handsoldering | Component family was inferred, but package size was not. |
| J1 | FTDI | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | GS2 | Connectors:GS2 | Component family was inferred, but package size was not. |
| J3 | I2C_1 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J4 | GS2 | Connectors:GS2 | Component family was inferred, but package size was not. |
| J5 | I2C_2 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J6 | I2C_3 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J7 | I2C_4 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J8 | Conn_A | Pin_Headers:Pin_Header_Straight_2x09_Pitch2.54mm | Component family was inferred, but package size was not. |
| J9 | Conn_B | Pin_Headers:Pin_Header_Straight_2x09_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | ICSP | Pin_Headers:Pin_Header_Straight_2x03_Pitch2.54mm | Component family was inferred, but package size was not. |
| J11 | RAW | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J12 | Conn_01x04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J13 | Conn_NTC | Pin_Headers:Pin_Header_Straight_2x01_Pitch2.54mm | Component family was inferred, but package size was not. |
| L1 |  LQH43CN100K03L | Inductors_SMD:L_1812_HandSoldering | No supported OOMP component family could be inferred. |
| Q1 | IRLML6244 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | IRLML5203 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q3 | IRF4905S | TO_SOT_Packages_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| REF** | MountingHole_2.2mm_M2_Pad_Via | Mounting_Holes:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| SW1 | CONFIG | Buttons_Switches_SMD:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| U1 | ATMEGA644PA-AU | Housings_QFP:TQFP-44_10x10mm_Pitch0.8mm | No supported OOMP component family could be inferred. |
| U2 | CC1101 | Homebrew:CC1101 | No supported OOMP component family could be inferred. |
| U3 | MAX1724 | TO_SOT_Packages_SMD:TSOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U4 | HT7533-1 | TO_SOT_Packages_SMD:SOT-89-3_Handsoldering | No supported OOMP component family could be inferred. |
| U5 | CC1101 | Homebrew:CC1101 | No supported OOMP component family could be inferred. |
| U6 | LM3480-3.3 | TO_SOT_Packages_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U7 | TXS0108EPWR | Housings_SSOP:TSSOP-20_4.4x6.5mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| Y1 | 8MHz/16MHz | Crystals:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexreinert/PCB)
