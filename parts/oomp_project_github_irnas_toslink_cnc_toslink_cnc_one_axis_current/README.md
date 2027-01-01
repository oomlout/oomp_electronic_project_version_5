# Receiver-Transceiver/receiver KiCAD project/ToslinkCNC_OneAxis

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_irnas_toslink_cnc_toslink_cnc_one_axis_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_irnas_toslink_cnc_toslink_cnc_one_axis_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 39 eligible references (51.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 79 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C6, C7, C8, C9, C10 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R6 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R7, R8, R9 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF,25V | VQFP44:TantalC_SizeB_EIA-3528_HandSoldering | Component family was inferred, but package size was not. |
| C5 | 10uF,25V | VQFP44:TantalC_SizeB_EIA-3528_HandSoldering | Component family was inferred, but package size was not. |
| J2 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J3 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J4 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| J5 | solder_bridge | solder_bridge:solder_bridge | No supported OOMP component family could be inferred. |
| P1 | CONN_01X04 | terminal_block_2_5mm_4pole:terminal_block_2_5mm_4pole | No supported OOMP component family could be inferred. |
| P2 | term_block | terminal_block_2_5mm:terminal_block_2_5mm | No supported OOMP component family could be inferred. |
| P3 | RPI_header | Pin_Headers:Pin_Header_Straight_2x13 | No supported OOMP component family could be inferred. |
| P4 | PoStep25-32 connector | VQFP44:VASCH5x2 | No supported OOMP component family could be inferred. |
| Q1 | RSR010N10FHATL | sot_32_standard:SOT-23 | Component family was inferred, but package size was not. |
| SW1 | DIP3 | OMRON_ELECTRONIC_COMPONENTS_A6S-3102-H_DIP_Switch:OMRON_ELECTRONIC_COMPONENTS_A6S-3102-H_DIP_Switch | No supported OOMP component family could be inferred. |
| U1 | TLV1117 | VQFP44:SOT-223 | No supported OOMP component family could be inferred. |
| U2 | CFPS-9-50M | CFPS-9-50M:CFPS-9-50M | No supported OOMP component family could be inferred. |
| U3 | XC9572XL | VQFP44:VQFP44 | No supported OOMP component family could be inferred. |
| U4 | DLT1111 | VQFP44:DLT1111 | No supported OOMP component family could be inferred. |
| U5 | DLR1111 | VQFP44:DLR1111 | No supported OOMP component family could be inferred. |
| U6 | DLT1111 | VQFP44:DLT1111 | No supported OOMP component family could be inferred. |
| U7 | TLP2704 | TLP2704:TLP2704 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/IRNAS/ToslinkCNC)
