# Kicad/CH376S Module/CH376S Module

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_homebrew8088_8088_pc_compatible_ch376_s_module_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_homebrew8088_8088_pc_compatible_ch376_s_module_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **1 of 14 eligible references (7.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R2 | 1 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.47uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 10nF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 10uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C4 | 22pF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C5 | 22pF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C6 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| C7 | 0.1uF | Capacitor_THT:C_Disc_D4.3mm_W1.9mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| P1 | HEADER | Connector_PinHeader_2.54mm:PinHeader_2x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | CH376 | Package_SO:SOIC-28W_7.5x17.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | LM1117-3.3 | Package_TO_SOT_THT:TO-220-3_Horizontal_TabDown | No supported OOMP component family could be inferred. |
| USB1 | Conn_01x04 | Connector_USB:USB_A_CONNFLY_DS1095-WNR0 | No supported OOMP component family could be inferred. |
| Y2 | 12 MHz | Crystal:Crystal_HC18-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/homebrew8088/8088-PC-Compatible)
