# ch32v30x/ch32v305-radioset/ch32v305-radioset

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_ch32v305_radioset_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_ch32v305_radioset_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **37 of 58 eligible references (63.8%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 98 other references. The PCB contains 71 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12, C15, C24, C25, C26, C27, C28 | 18 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C14, C16, C17, C18, C19, C20, C21, C22, C23 | 10 | [`electronic_capacitor_0402_10_pico_farad`](https://oom.lt/electronic_capacitor_0402_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J4, J5, J6 | 4 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R11 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | R | RF_Antenna:Coilcraft_MA5532-AE_RFID | No supported OOMP component family could be inferred. |
| A2 | R | RF_Antenna:Coilcraft_MA5532-AE_RFID | No supported OOMP component family could be inferred. |
| A3 | R | RF_Antenna:Coilcraft_MA5532-AE_RFID | No supported OOMP component family could be inferred. |
| A4 | R | RF_Antenna:Coilcraft_MA5532-AE_RFID | No supported OOMP component family could be inferred. |
| A5 | R | Resistor_SMD:R_2010_5025Metric | No supported OOMP component family could be inferred. |
| A6 | R | Resistor_SMD:R_2010_5025Metric | No supported OOMP component family could be inferred. |
| A7 | R | Resistor_SMD:R_2010_5025Metric | No supported OOMP component family could be inferred. |
| A8 | R | Resistor_SMD:R_2010_5025Metric | No supported OOMP component family could be inferred. |
| J1 | USB_C_Receptacle_USB2.0_14P | cnhardware:USB_C_MOD_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| L1 | 470nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | CH32V305GBU6 | Package_DFN_QFN:QFN-28-1EP_4x4mm_P0.4mm_EP2.3x2.3mm | No supported OOMP component family could be inferred. |
| U2 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U3 | RCLAMP0502N | cnhardware:DFN-6_1.2x1.0mm_P0.4mm | No supported OOMP component family could be inferred. |
| U4 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U5 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U6 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U7 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U8 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U9 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| U10 | CH570Q | Package_DFN_QFN:DFN-10-1EP_3x3mm_P0.5mm_EP1.7x2.5mm | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
