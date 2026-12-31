# csad10/CSAD10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_myriadrf_lc_clock_csad10_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_myriadrf_lc_clock_csad10_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **40 of 61 eligible references (65.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C30, C31, C32 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9, C10, C16, C17, C18, C19, C20, C24, C25, C26, C27, C28, C29 | 16 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11, C12, C13, C14, C15 | 5 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C21, C22, C23 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_680_ohm`](https://oom.lt/electronic_resistor_0603_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R12 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | MA4E133B1-1146T | Package_TO_SOT_SMD:SOT-323_SC-70 | Component family was inferred, but package size was not. |
| FB1 | 60R @ 100MHz | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | 22-23-2021 | Connector_Molex:Molex_KK-254_AE-6410-02A_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | USB4110-GF-A | ABOP_Parts:USB_C_Receptacle_GCT_USB4110-xx-A_16P_TopMnt_Horizontal | Component family was inferred, but package size was not. |
| J5 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J6 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J7 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J8 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J9 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J10 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J11 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J12 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J13 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J14 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J15 | U.FL-R-SMT(01) | ABOP_Parts:Connector_RF_Hirose_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| R11 | 604R | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 50R | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| T1 | WBC16-1T | ABOP_Parts:Transformer_Coilcraft_WBC_Series | No supported OOMP component family could be inferred. |
| U1 | AP7361C-33E | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U2 | LTC6957IMS-3 | Package_SO:MSOP-12_3x4mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | LMK00101 | ABOP_Parts:WQFN-32-1EP_5x5mm_P0.5mm_EP3.1x3.1mm_ThermalVias | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/myriadrf/lc-clock)
