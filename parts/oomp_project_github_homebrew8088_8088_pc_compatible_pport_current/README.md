# Kicad/Other PCBs/PPort/PPort

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_homebrew8088_8088_pc_compatible_pport_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_homebrew8088_8088_pc_compatible_pport_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 22 eligible references (9.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C4 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| J1 | PORT C | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | PORT B | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | PORT A | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J6 | 8255 BASE PORT | Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Bus_ISA_8bit | My:BUS_8_BIT | No supported OOMP component family could be inferred. |
| R | L | Motherboard:Large_Via | Component family was inferred, but package size was not. |
| RN1 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN3 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN4 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN5 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN6 | 4.7k OHM | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | 8255 | Package_DIP:DIP-40_W15.24mm | No supported OOMP component family could be inferred. |
| U2 | 74LS138 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | 74LS138 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |
| U4 | 74LS138 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/homebrew8088/8088-PC-Compatible)
