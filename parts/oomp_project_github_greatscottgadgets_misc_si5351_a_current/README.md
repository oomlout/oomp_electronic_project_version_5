# evaluation-boards/Si5351A/Si5351A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_misc_si5351_a_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_misc_si5351_a_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **46 of 84 eligible references (54.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 90 other references. The PCB contains 84 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C6, C7, C9, C10, C12, C14, C15, C16 | 12 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17 | 1 | [`electronic_capacitor_0402_33_pico_farad`](https://oom.lt/electronic_capacitor_0402_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18 | 1 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H3 | 1 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R8, R9, R10, R13, R14, R15, R16, R17 | 10 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R7, R18, R19, R20, R21, R22, R23, R24, R25, R26, R27, R28, R29, R31, R32 | 17 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | C | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C8 | C | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C11 | C | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C13 | C | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C19 | C | Capacitor_SMD:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| H1 | hole | MountingHole:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| H2 | hole | MountingHole:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| H4 | hole | MountingHole:MountingHole_2.2mm_M2_Pad_Via | Component family was inferred, but package size was not. |
| J1 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J2 | Conn_02x05_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J6 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J7 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J8 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J9 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J10 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J11 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J12 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J13 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J14 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| J15 | Conn_Coaxial | Si5351A:SMA-EDGE | Component family was inferred, but package size was not. |
| R4 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R6 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R30 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R33 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| U1 | 74AUP2G58GU | Si5351A:XQFN10 | No supported OOMP component family could be inferred. |
| U2 | 74AUP2G58GU | Si5351A:XQFN10 | No supported OOMP component family could be inferred. |
| U3 | 74LVC1G3157 | Si5351A:XSON6 | No supported OOMP component family could be inferred. |
| U4 | 74LVC1G3157 | Si5351A:XSON6 | No supported OOMP component family could be inferred. |
| U5 | Si5351A-B-GT | Package_SO:MSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |
| U6 | 74AUP2G58GU | Si5351A:XQFN10 | No supported OOMP component family could be inferred. |
| U7 | 74AUP2G58GU | Si5351A:XQFN10 | No supported OOMP component family could be inferred. |
| U8 | 74AUP2G58GU | Si5351A:XQFN10 | No supported OOMP component family could be inferred. |
| U9 | 74LVC1G80 | Package_TO_SOT_SMD:SOT-353_SC-70-5 | No supported OOMP component family could be inferred. |
| X1 | KC2520Z | Oscillator:Oscillator_SMD_Kyocera_KC2520Z-4Pin_2.5x2.0mm | No supported OOMP component family could be inferred. |
| X2 | SiT2018B | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| Y1 | Crystal_GND24_Small | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |
| Y2 | Crystal_GND24_Small | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/greatscottgadgets/misc)
