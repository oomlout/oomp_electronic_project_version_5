# PCB/Keyboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rasmus_b_usb_keyboard_adapter_keyboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rasmus_b_usb_keyboard_adapter_keyboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 33 eligible references (48.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C9 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C6, C7, C8 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0402_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 6.2pF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 6.2pF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| F1 | 500mA | Fuse:Fuse_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | RESET | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J2 | SCK | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J3 | MISO | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J4 | MOSI | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J5 | VBUS | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J6 | 5V | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J7 | D- | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J8 | D+ | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| J9 | GND | RB-SMD-Connectors:TESTPOINT-1mm-NO_TEXT | No supported OOMP component family could be inferred. |
| KB1 | KEYBOARD-PSION-5MX | USB-Keyboard-Adapter-LIBRARY:FPC_22p-JUSHUO_AFC01-S22FCC-00 | No supported OOMP component family could be inferred. |
| P1 | USB_OTG | Connector_USB:USB_Micro-B_Amphenol_10118194_Horizontal | No supported OOMP component family could be inferred. |
| SW1 | RESET | RB-SMD-Switches:ALPS-SKRMAAE010 | No supported OOMP component family could be inferred. |
| U1 | ATMEGA32U4-QFN44 | Package_DFN_QFN:QFN-44-1EP_7x7mm_P0.5mm_EP5.2x5.2mm | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | Crystal:Crystal_SMD_Abracon_ABM10-4Pin_2.5x2.0mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RasmusB/USB-Keyboard-Adapter)
