# hardware/esp32-tlk110/esp32-tlk110

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kazkojima_esp32_phy_esp32_tlk110_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kazkojima_esp32_phy_esp32_tlk110_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **40 of 52 eligible references (76.9%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| board_only_00000000 | 1 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1, C22 | 2 | [`electronic_capacitor_1210_100_micro_farad`](https://oom.lt/electronic_capacitor_1210_100_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C5, C6, C8, C9, C11, C13, C14, C16, C18, C19 | 13 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C10, C12, C15, C17, C20, C21 | 7 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_diode_switching_sod_123_onsemi_1n4148w`](https://oom.lt/electronic_diode_switching_sod_123_onsemi_1n4148w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R10 | 3 | [`electronic_resistor_0603_49_9_ohm`](https://oom.lt/electronic_resistor_0603_49_9_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R16 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | RJ45-TRANS-ONLY | esp32-tlk110:RJ45_Trans_Only | No supported OOMP component family could be inferred. |
| J3 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.00mm | Component family was inferred, but package size was not. |
| L1 | FB | Resistors_SMD:R_1210_HandSoldering | No supported OOMP component family could be inferred. |
| R9 | R_Small | Resistors_SMD:R_0603 | The component value could not be normalized into an OOMP ID. |
| R12 | 4.87k | Resistors_SMD:R_0603 | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | SW_Push | esp32-tlk110:LS6J2M | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | esp32-tlk110:LS6J2M | No supported OOMP component family could be inferred. |
| U1 | BD5230G | TO_SOT_Packages_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U2 | ESP-WROOM-32 | esp32-tlk110:ESP32-WROOM-fixed | No supported OOMP component family could be inferred. |
| U3 | TLK110 | Housings_QFP:LQFP-48_7x7mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| X1 | KC7050A-C3 | esp32-tlk110:kyocera_kc7050a_c5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/kazkojima/esp32-phy)
