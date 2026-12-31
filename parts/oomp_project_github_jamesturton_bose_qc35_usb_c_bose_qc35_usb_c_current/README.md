# bose-qc35-usb-c

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jamesturton_bose_qc35_usb_c_bose_qc35_usb_c_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jamesturton_bose_qc35_usb_c_bose_qc35_usb_c_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 37 eligible references (62.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_1_6_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_6_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R21 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R20 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_7500_ohm`](https://oom.lt/electronic_resistor_0402_7500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_3900_ohm`](https://oom.lt/electronic_resistor_0402_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_1200_ohm`](https://oom.lt/electronic_resistor_0402_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0402_510_ohm`](https://oom.lt/electronic_resistor_0402_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R14, R15, R16 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R22 | 1 | [`electronic_resistor_0402_220000_ohm`](https://oom.lt/electronic_resistor_0402_220000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | BAT54CW | Package_TO_SOT_SMD:SOT-323_SC-70 | Component family was inferred, but package size was not. |
| FB1 | 330R @ 100MHz | Fuse:Fuse_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| J1 | 502426-2030 | Connector_Molex:Molex_SlimStack_502426-2010_2x10_P0.40mm_Vertical | Component family was inferred, but package size was not. |
| J2 | 2171790001 | library:USB_C_Receptacle_Molex_2171790001 | Component family was inferred, but package size was not. |
| J3 | 51281-0598 | Connector_FFC-FPC:TE_0-1734839-5_1x05-1MP_P0.5mm_Horizontal | Component family was inferred, but package size was not. |
| Q1 | BC846BM3T5G | Package_TO_SOT_SMD:SOT-723 | Component family was inferred, but package size was not. |
| R1 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R2 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R3 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R4 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R17 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R18 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R19 | CG0402MLC-05LG | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| U1 | TPS25200 | Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jamesturton/bose-qc35-usb-c)
