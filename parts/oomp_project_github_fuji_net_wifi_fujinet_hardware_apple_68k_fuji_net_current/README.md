# Apple-Mac-68k/Apple-68k-FujiNet-Rev0/Apple-68k-FujiNet-Rev0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_apple_68k_fuji_net_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_apple_68k_fuji_net_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 25 eligible references (44.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_quarter_watt_through_hole_270_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 47uF 10v | Capacitor_Tantalum_SMD:CP_EIA-3528-15_AVX-H_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| C2 | 100uF 10V | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| D1 | WIFI_WHITE | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D2 | BUS_ORANGE | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| D3 | 1N5817 | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | Apple IDC-20 | Connector_IDC:IDC-Header_2x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | Logic Analyzer | Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| P1 | ST-TF-003A | ST-TF-003A:SUNTECH_ST-TF-003A | No supported OOMP component family could be inferred. |
| RN1 | 10K | Resistor_THT:R_Array_SIP9 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| S1 | EG1213 | EG1213:SW_EG1213 | No supported OOMP component family could be inferred. |
| SW1 | ButtonA | Button_Switch_THT:SW_PUSH_6mm_H5mm | No supported OOMP component family could be inferred. |
| SW2 | Safe Reset | Button_Switch_THT:SW_PUSH_6mm_H5mm | No supported OOMP component family could be inferred. |
| U1 | Pico | Tersteeg:RPi_Pico_THT | No supported OOMP component family could be inferred. |
| U2 | ESP32-DevKitC-VE | ESP32-DEVKITC-32U:MODULE_ESP32-DEVKITC-32U | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/FujiNetWIFI/fujinet-hardware)
