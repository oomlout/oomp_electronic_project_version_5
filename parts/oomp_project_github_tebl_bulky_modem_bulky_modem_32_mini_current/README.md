# BulkyModem-32 Mini/BulkyModem-32 Mini

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_modem_bulky_modem_32_mini_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tebl_bulky_modem_bulky_modem_32_mini_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 25 eligible references (32.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R6 | 5 | [`electronic_resistor_quarter_watt_through_hole_2200_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R18 | 2 | [`electronic_resistor_quarter_watt_through_hole_10000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ESP32-WROOM-32 | esp32_dev_board:ESP32-WROOM-32D_30_Alternate | No supported OOMP component family could be inferred. |
| C1 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 1uF | BulkyModem:CP_Radial_D4.0mm_P2.00mm_Custom | Component family was inferred, but package size was not. |
| C3 | 1uF | BulkyModem:CP_Radial_D4.0mm_P2.00mm_Custom | Component family was inferred, but package size was not. |
| C4 | 1uF | BulkyModem:CP_Radial_D4.0mm_P2.00mm_Custom | Component family was inferred, but package size was not. |
| C5 | 1uF | BulkyModem:CP_Radial_D4.0mm_P2.00mm_Custom | Component family was inferred, but package size was not. |
| C8 | 100nF | Capacitor_THT:C_Disc_D4.7mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | TX | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | RX | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | RTS | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D4 | CTS | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D5 | DCD | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D14 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D15 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | DCE | RND_DSUB:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset7.70mm_Housed_MountingHolesOffset9.12mm | No supported OOMP component family could be inferred. |
| U3 | MAX232 | Package_DIP:DIP-16_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| U6 | 74HCT32 | Package_DIP:DIP-14_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tebl/BulkyModem)
