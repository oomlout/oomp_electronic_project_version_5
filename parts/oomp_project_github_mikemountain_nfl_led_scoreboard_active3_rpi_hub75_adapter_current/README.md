# matrix/adapter/active-3/active3-rpi-hub75-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mikemountain_nfl_led_scoreboard_active3_rpi_hub75_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mikemountain_nfl_led_scoreboard_active3_rpi_hub75_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 24 eligible references (25.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_1206_22_micro_farad`](https://oom.lt/electronic_capacitor_1206_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 22u | Capacitors_ThroughHole:C_Radial_D6.3_L11.2_P2.5 | Component family was inferred, but package size was not. |
| P1 | CONN_02X20 | Pin_Headers:Pin_Header_Straight_2x20 | No supported OOMP component family could be inferred. |
| P2 | +5V | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| P3 | RxD | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| P4 | GND | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| P5 | GND | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P7 | CONN_02X01 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P8 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P20 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| P21 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| Panel-1 | CONN_02X08 | Pin_Headers:Pin_Header_Straight_2x08 | No supported OOMP component family could be inferred. |
| Panel-2 | CONN_02X08 | Pin_Headers:Pin_Header_Straight_2x08 | No supported OOMP component family could be inferred. |
| Panel-3 | CONN_02X08 | Pin_Headers:Pin_Header_Straight_2x08 | No supported OOMP component family could be inferred. |
| U1 | 74HCT245 | Housings_SOIC:SOIC-20_7.5x12.8mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U2 | 74HCT245 | Housings_SOIC:SOIC-20_7.5x12.8mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | 74HCT245 | Housings_SOIC:SOIC-20_7.5x12.8mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U4 | 74HCT245 | Housings_SOIC:SOIC-20_7.5x12.8mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mikemountain/nfl-led-scoreboard)
