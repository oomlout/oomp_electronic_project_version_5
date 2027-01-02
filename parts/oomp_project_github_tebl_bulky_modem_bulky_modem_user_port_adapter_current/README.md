# BulkyModem UserPort Adapter/BulkyModem UserPort Adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_modem_bulky_modem_user_port_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_modem_bulky_modem_user_port_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 26 eligible references (26.9%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R4, R6 | 3 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_quarter_watt_through_hole_2200_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 10uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| D1 | 1N4731A | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | PWR | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | EN | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D4 | 1N4731A | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D5 | 1N5819 | BulkyModem:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D6 | 1N5819 | BulkyModem:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | C64_UserPort | C64_User_Port:C64_User-Port | No supported OOMP component family could be inferred. |
| J3 | BulkyModem | BulkyModem:UserPort_Adapter_IDC | No supported OOMP component family could be inferred. |
| JP1 | UP9600 | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| JP2 | UP9600 | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| M1 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M2 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M3 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| M4 | Mounting | mounting:M3_pin | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| Q2 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| U1 | 74HCT244 | Package_DIP:DIP-20_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BulkyModem)
