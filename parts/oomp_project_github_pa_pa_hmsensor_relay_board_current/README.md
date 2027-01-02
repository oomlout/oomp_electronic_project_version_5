# AddOns/RelayBoard/RelayBoard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pa_pa_hmsensor_relay_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pa_pa_hmsensor_relay_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 37 eligible references (62.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3, D5, D7 | 4 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D4, D6, D8 | 4 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R6, R7, R9, R10, R12 | 8 | [`electronic_resistor_0805_1500_ohm`](https://oom.lt/electronic_resistor_0805_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R8, R11 | 4 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 47µF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-T_EIA-3528-12_Reflow | Component family was inferred, but package size was not. |
| P1 | CONN_01X04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P2 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P4 | CONN_01X08 | Pin_Headers:Pin_Header_Straight_1x08_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | BC817 | SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q2 | BC817 | SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q3 | BC817 | SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q4 | BC817 | SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| SW1 | SPST | Buttons_Switches_SMD:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW2 | SPST | Buttons_Switches_SMD:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW3 | SPST | Buttons_Switches_SMD:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| SW4 | SPST | Buttons_Switches_SMD:SW_SPST_FSMSM | No supported OOMP component family could be inferred. |
| U1 | MCP1703-SOT23-3 | SMD:SOT-23-3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/pa-pa/HMSensor)
