# Hardware/KiCad/ps_slash_2/ps2mkb/ps2mkb

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_clydeshaffer_gametank_ps2mkb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_clydeshaffer_gametank_ps2mkb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **1 of 27 eligible references (3.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONNPS2 | Mini-DIN-6 | Library:MiniDin6 | Component family was inferred, but package size was not. |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| InRegHigh1 | 74HC595 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| InRegLow1 | 74HC595 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| OutRegHigh1 | 74HC165 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| OutRegLow1 | 74HC165 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| PacketClockHigh1 | 74HC164 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| PacketClockLow1 | 74HC164 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| ParityGen1 | 74HC280 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| R1 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| R2 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| R3 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| R4 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| R5 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| R6 | R_US | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P2.54mm_Vertical | The component value could not be normalized into an OOMP ID. |
| RN1 | R_Network08 47k | Resistor_THT:R_Array_SIP9 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| SW1 | SW_DIP_x08 | Button_Switch_THT:SW_DIP_SPSTx08_Slide_9.78x22.5mm_W7.62mm_P2.54mm | No supported OOMP component family could be inferred. |
| U2 | 74HC573 | Package_DIP:DIP-20_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | 74HC688 | Package_DIP:DIP-20_W7.62mm | No supported OOMP component family could be inferred. |
| U4 | 74HC573 | Package_DIP:DIP-20_W7.62mm | No supported OOMP component family could be inferred. |
| U5 | 74HC03 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| U6 | 74HC04 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| U7 | ~ | Library:ExBus_Edge | No supported OOMP component family could be inferred. |
| U8 | TS12A4515P | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U9 | 74HC74 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |
| U11 | 74HC32 | Package_DIP:DIP-14_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/clydeshaffer/gametank)
