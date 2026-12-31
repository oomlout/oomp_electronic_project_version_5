# hardware/Meow Meow

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_meow_meow_meow_meow_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_meow_meow_meow_meow_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **12 of 34 eligible references (35.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C7 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0805_5100_ohm`](https://oom.lt/electronic_resistor_0805_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 0.5A | Resistors_SMD:R_1812_HandSoldering | Component family was inferred, but package size was not. |
| J1 | Conn_Left | Connector_PinSocket_2.54mm:PinSocket_1x16_P2.54mm_Vertical_SMD_Pin1Right | Component family was inferred, but package size was not. |
| J2 | Conn_Right | Connector_PinSocket_2.54mm:PinSocket_1x12_P2.54mm_Vertical_SMD_Pin1Right | Component family was inferred, but package size was not. |
| J3 | SWD | Connector:Tag-Connect_TC2030-IDC-NL_2x03_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| L1 | 50Ω at 20MHz and 220Ω at 100MHz | Inductor_SMD:L_0805_2012Metric | No supported OOMP component family could be inferred. |
| P1 | SPACE | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P2 | KEY_DOWN_ARROW | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P3 | KEY_RIGHT_ARROW | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P4 | USB_C_Plug_USB2.0 | Connectors:C393939 | Component family was inferred, but package size was not. |
| P5 | KEY_LEFT_ARROW | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P6 | D | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P7 | S | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P8 | MOUSE_LEFT | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P10 | A | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P11 | W | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| P12 | KEY_UP_ARROW | Connectors_EC:SEWALLI_renew | No supported OOMP component family could be inferred. |
| PCB** | — | PCB_FeatherWing | No supported OOMP component family could be inferred. |
| svg2mod | meowmeow | MeowMeow:meowMeow | No supported OOMP component family could be inferred. |
| SW1 | RESET | Buttons_Switches_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| U1 | ATSAML21G18B-MUT | Package_DFN_QFN:QFN-48-1EP_7x7mm_P0.5mm_EP5.15x5.15mm | No supported OOMP component family could be inferred. |
| U2 | AP2114-HA | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U3 | ATSAML21G18B-AUT | Package_QFP:TQFP-48_7x7mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/MeowMeow)
