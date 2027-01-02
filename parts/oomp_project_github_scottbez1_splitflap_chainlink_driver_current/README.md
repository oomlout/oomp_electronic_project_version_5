# electronics/chainlinkDriver/chainlinkDriver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_scottbez1_splitflap_chainlink_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_scottbez1_splitflap_chainlink_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 65 eligible references (61.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6, C7, C9, C10, C11, C12 | 10 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4, D5, D6 | 6 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4, H5 | 5 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J8, J9, J10, J11, J14, J15 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R10 | 6 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R11, R12, R14 | 7 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | Capacitor_SMD:CP_Elec_8x10 | Component family was inferred, but package size was not. |
| C8 | 10uF | Capacitor_SMD:CP_Elec_4x5.3 | Component family was inferred, but package size was not. |
| H6 | MountingHole | JLCPCB:AssemblyToolingHole | Component family was inferred, but package size was not. |
| H7 | MountingHole | JLCPCB:AssemblyToolingHole | Component family was inferred, but package size was not. |
| J3 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J5 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J6 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J12 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J13 | Motor | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J16 | Power | ScrewTerminals:Generic-5.08-2P | No supported OOMP component family could be inferred. |
| J17 | Power | ScrewTerminals:Generic-5.08-2P | No supported OOMP component family could be inferred. |
| J18 | Power | ScrewTerminals:Generic-5.08-2P | No supported OOMP component family could be inferred. |
| J19 | IDC | ModifiedSymbols:IDC-Header_2x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J20 | IDC | ModifiedSymbols:IDC-Header_2x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | 74HC595 | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U2 | TPL7407L | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U3 | 74HC125 | ModifiedSymbols:SOIC-14_3.9x8.7mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U4 | 74HC165 | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U5 | 74HC595 | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U6 | TPL7407L | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U7 | 74HC595 | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U8 | TPL7407L | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U9 | 74HC595 | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | No supported OOMP component family could be inferred. |
| U10 | TPL7407L | ModifiedSymbols:SOIC-16_3.9x9.9mm_P1.27mm_silk | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/scottbez1/splitflap)
