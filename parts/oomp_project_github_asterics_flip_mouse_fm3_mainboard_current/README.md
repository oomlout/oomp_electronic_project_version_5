# Hardware/PCB-design/mainboard/FM3_mainboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_fm3_mainboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_asterics_flip_mouse_fm3_mainboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 38 eligible references (26.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5, C6 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_1210_100_micro_farad`](https://oom.lt/electronic_capacitor_1210_100_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ABX00052 - Arduino Nano RP2040 Connect | FLipMouse:NANO_33_Footprint_SMD_Castell_AlignmentHoles | No supported OOMP component family could be inferred. |
| BZ1 | PKMCS0909E4000 | Buzzer_Beeper:Buzzer_Murata_PKMCS0909E | No supported OOMP component family could be inferred. |
| D1 | SFH4045 | FLipMouse:SFH4045N | Component family was inferred, but package size was not. |
| D2 | SFH4045 | FLipMouse:SFH4045N | Component family was inferred, but package size was not. |
| D3 | SFH4045 | FLipMouse:SFH4045N | Component family was inferred, but package size was not. |
| D4 | SFH4045 | FLipMouse:SFH4045N | Component family was inferred, but package size was not. |
| D5 | 5mm WS2812B | FLipMouse:NeopixelTHT | Component family was inferred, but package size was not. |
| D6 | 5mm WS2812B | FLipMouse:NeopixelTHT | Component family was inferred, but package size was not. |
| D8 | PESD5V0S1BA,115 | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D9 | PESD5V0S1BA,115 | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| J1 | Conn_01x04_Male | FLipMouse:pressure_sensor | Component family was inferred, but package size was not. |
| J2 | SSM-104-L-SV | Connector_PinSocket_2.54mm:PinSocket_1x04_P2.54mm_Vertical_SMD_Pin1Right | Component family was inferred, but package size was not. |
| J3 | FC68125 | FLipMouse:FC68125 | No supported OOMP component family could be inferred. |
| J4 | FC68125 | FLipMouse:FC68125 | No supported OOMP component family could be inferred. |
| J5 | 690367280676 | FLipMouse:690367280676 | Component family was inferred, but package size was not. |
| J6 | 009159005551906 | FLipMouse:009159005551906 | Component family was inferred, but package size was not. |
| J6-1 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| J6-2 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| J6-3 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| J7-1 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| J7-2 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| J7-3 | TestPoint | Connector_Wire:SolderWirePad_1x01_SMD_1x2mm | No supported OOMP component family could be inferred. |
| NT1 | NetTie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| Q2 | BSS806 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| SW1 | SKHHLQA010 | Button_Switch_THT:SW_Tactile_SPST_Angled_PTS645Vx58-2LFS | Component family was inferred, but package size was not. |
| SW2 | EVQP7C01P | Button_Switch_SMD:SW_SPST_EVQP7C | No supported OOMP component family could be inferred. |
| U1 | MIC5504-3.3YM5 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | TSOP4838 | OptoDevice:Vishay_MOLD-3Pin | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/asterics/FLipMouse)
