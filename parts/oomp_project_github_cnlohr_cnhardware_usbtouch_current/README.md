# ch32v003/usbtouch/usbtouch

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_usbtouch_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_cnlohr_cnhardware_usbtouch_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 32 eligible references (31.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6 | 6 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_torex_xc6206p332mr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D2 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D3 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D4 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D5 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D6 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D7 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| D8 | ~ | cnhardware:XL-1615RGBC-WS2812B | Component family was inferred, but package size was not. |
| J1 | USB_C_Receptacle_USB2.0 | cnhardware:USB_C_PADDLE | Component family was inferred, but package size was not. |
| J2 | GND | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| J3 | LEFT | usbtouch:DPAD | Component family was inferred, but package size was not. |
| J4 | DOWN | usbtouch:DPAD | Component family was inferred, but package size was not. |
| J5 | UP | usbtouch:DPAD | Component family was inferred, but package size was not. |
| J6 | RIGHT | usbtouch:DPAD | Component family was inferred, but package size was not. |
| J7 | SEL | usbtouch:STARTSEL | Component family was inferred, but package size was not. |
| J8 | START | usbtouch:STARTSEL | Component family was inferred, but package size was not. |
| J9 | A | usbtouch:AB | Component family was inferred, but package size was not. |
| J10 | B | usbtouch:AB | Component family was inferred, but package size was not. |
| J11 | 3v3 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| J12 | SWIO | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| J13 | WS2812 | Connector_PinHeader_2.54mm:PinHeader_1x01_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | CH32V003F4U6 | Package_DFN_QFN:QFN-20-1EP_3x3mm_P0.4mm_EP1.65x1.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/cnlohr/cnhardware)
