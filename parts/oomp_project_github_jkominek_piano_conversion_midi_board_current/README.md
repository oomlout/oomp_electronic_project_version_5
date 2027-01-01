# hardware/midi-board/midi-board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_midi_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_midi_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 34 eligible references (38.2%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7, C8 | 5 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | Vf>=4 | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| FB1 | Ferrite | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB3 | Ferrite | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB4 | Ferrite | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB5 | FB | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB6 | FB | Inductor_SMD:L_0805_2012Metric_Pad1.05x1.20mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | MIDI OUT | footprints:SDS-50J | No supported OOMP component family could be inferred. |
| J2 | MIDI IN | footprints:SDS-50J | No supported OOMP component family could be inferred. |
| J3 | Qwiic | Connectors_JST:JST_SH_SM04B-SRSS-TB_04x1.00mm_Angled | Component family was inferred, but package size was not. |
| J6 | Qwiic | Connectors_JST:JST_SH_SM04B-SRSS-TB_04x1.00mm_Angled | Component family was inferred, but package size was not. |
| J7 | UART | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | Component family was inferred, but package size was not. |
| J8 | I2C | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J10 | Conn_02x02_Odd_Even | Pin_Headers:Pin_Header_Straight_2x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| Q1 | Q_NPN_BEC | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | Q_NPN_BEC | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R1 | R_A | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R2 | R_O | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R3 | R_C | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| U1 | STM32G030Fx | Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | TLP185(SE | Housings_SOIC:SO-6_4.4x3.6mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jkominek/piano-conversion)
