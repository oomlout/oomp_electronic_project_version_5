# FPGA Cards/ITX-65C816/Rev1/RETRO-65C816

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_retro_65_c816_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_retro_65_c816_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 48 eligible references (6.2%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C2 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C3 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C4 | Cap, 10uF (1206) | Capacitor_SMD:C_1210_3225Metric_Pad1.42x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C5 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C6 | Cap, 10uF (1206) | Capacitor_SMD:C_1210_3225Metric_Pad1.42x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C7 | Cap, 10uF (1206) | Capacitor_SMD:C_1210_3225Metric_Pad1.42x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C8 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| C9 | Cap, 0.1uF (0805) | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| D1 | LED, 3mm | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | LED, 3mm | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| H1 | Header, Strt, 1x2 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| J1 | Header, Strt, 2x25 | Connector_PinHeader_2.54mm:PinHeader_2x25_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Header, Strt, 1x4 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J4 | Conn, USB B | Connector_USB:USB_B_OST_USB-B1HSxx_Horizontal | Component family was inferred, but package size was not. |
| J7 | Header, Strt, 2x32 | Connector_PinHeader_2.54mm:PinHeader_2x32_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J8 | Header, Strt, 2x32 | Connector_PinHeader_2.54mm:PinHeader_2x32_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| L1 | Ind, MI0805K601R-10 (0805) | Inductor_SMD:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | No supported OOMP component family could be inferred. |
| MTG1 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG4 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| P1 | 634-015-274-906 (DB15HD) | LandBoards_Conns:DB_15F-VGA-fixed | No supported OOMP component family could be inferred. |
| P2 | PS2_DIN6 | LandBoards_Conns:Connector_Mini-DIN_Female_6Pin_2rows | No supported OOMP component family could be inferred. |
| P4 | SD Socket, GMC020080HR | LandBoards_Conns:SD_CARD | No supported OOMP component family could be inferred. |
| R1 | Res, 10K (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R2 | Res, 10K (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R3 | Res, 22 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R4 | Res, 22 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R5 | Res, 330 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R6 | Res, 330 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R7 | Res, 10K (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R8 | Res, 845 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R9 | Res, 422 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R10 | Res, 845 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R11 | Res, 422 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R12 | Res, 845 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R13 | Res, 422 (0805) | Resistor_SMD:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| TEST | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | NCP1117ST33T3G | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U2 | FT230XS-U | Package_SO:SSOP-16_3.9x4.9mm_P0.635mm | No supported OOMP component family could be inferred. |
| U3 | IS62WV10248EBLL-45TLI | Package_SO:TSOP-II-44_10.16x18.41mm_P0.8mm | No supported OOMP component family could be inferred. |
| U4 | W65C816S6TQG-14 | Package_QFP:TQFP-44_10x10mm_P0.8mm | No supported OOMP component family could be inferred. |
| U5 | TXS0104EDR | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
