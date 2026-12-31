# KiCad/Phat/USB-2-232

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lime_programming_usb_serial_mouse_adapter_usb_2_232_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lime_programming_usb_serial_mouse_adapter_usb_2_232_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 24 eligible references (50.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_1206_1_micro_farad`](https://oom.lt/electronic_capacitor_1206_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_1206_4700_ohm`](https://oom.lt/electronic_resistor_1206_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_1206_1000_ohm`](https://oom.lt/electronic_resistor_1206_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED_Small | USB-2-232:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | LED_Small | USB-2-232:LED_D3.0mm | Component family was inferred, but package size was not. |
| J1 | Conn_01x06_Male | USB-2-232:PinHeader_ALT_SERIAL_OUT | Component family was inferred, but package size was not. |
| J2 | PWR-PINH | USB-2-232:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | USB-PINHEADER | USB-2-232:PinSocket_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| REF** | JLCPCB mounting hole | USB-2-232:JLCPCB mounting hole | Component family was inferred, but package size was not. |
| rs232_1 | DB9_Female_MountingHoles | Connector_Dsub:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset7.70mm_Housed_MountingHolesOffset9.12mm | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SW_DIP_x06 | USB-2-232:SW_DIP_SPSTx06_Slide_9.78x17.42mm_W7.62mm_P2.54mm | No supported OOMP component family could be inferred. |
| SW2 | SW_MEC_5E | USB-2-232:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| U1 | MAX232 | usbpico:max232_SMD | No supported OOMP component family could be inferred. |
| U2 | PICO_RP2040 | USB-2-232:RPi_Pico_SMD_TH | No supported OOMP component family could be inferred. |
| USB1 | USB_A | USB-2-232:USB_A_Wuerth_614004134726_Horizontal | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/LimeProgramming/USB-serial-mouse-adapter)
