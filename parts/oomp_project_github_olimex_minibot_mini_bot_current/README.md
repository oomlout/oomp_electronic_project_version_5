# HARDWARE/MiniBot_RevA

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_minibot_mini_bot_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_minibot_mini_bot_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 28 eligible references (21.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_22_micro_farad`](https://oom.lt/electronic_capacitor_1206_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_1206_180_ohm`](https://oom.lt/electronic_resistor_1206_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_1206_4700_ohm`](https://oom.lt/electronic_resistor_1206_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | Battery | OLIMEX_Connectors-FP:CR2032H_PTH | No supported OOMP component family could be inferred. |
| BAT_CON2 | BAT_CON | OLIMEX_Connectors-FP:LIPO_BAT_VERTICAL_DW02S | No supported OOMP component family could be inferred. |
| CON1 | LEFT MOTOR | OLIMEX_Connectors-FP:MIC-TERES | No supported OOMP component family could be inferred. |
| CON2 | RIGHT MOTOR | OLIMEX_Connectors-FP:MIC-TERES | No supported OOMP component family could be inferred. |
| EXT1 | nRF | OLIMEX_Connectors-FP:HN1x9 | No supported OOMP component family could be inferred. |
| FET1 | WNM2016-3 | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| FET2 | WNM2016-3 | OLIMEX_Transistors-FP:SOT23 | Component family was inferred, but package size was not. |
| LED1 | RED 3mm | OLIMEX_LEDs-FP:LED-3mm-PTH-KA | Component family was inferred, but package size was not. |
| LED2 | RED 3mm | OLIMEX_Transistors-FP:LED-EDGE | Component family was inferred, but package size was not. |
| LED3 | RED 3mm | OLIMEX_Transistors-FP:LED-EDGE | Component family was inferred, but package size was not. |
| Q1 | L932P3BT | OLIMEX_LEDs-FP:LED-3mm-PTH-KA | Component family was inferred, but package size was not. |
| Q2 | L932P3BT | OLIMEX_LEDs-FP:LED-3mm-PTH-KA | Component family was inferred, but package size was not. |
| Q3 | L932P3BT | OLIMEX_Transistors-FP:L34x-EDGE | Component family was inferred, but package size was not. |
| Q4 | L932P3BT | OLIMEX_Transistors-FP:L34x-EDGE | Component family was inferred, but package size was not. |
| REF** | Oval_Drill_Motor | OLIMEX_Other-FP:Oval_Drill_Motor | No supported OOMP component family could be inferred. |
| SJ1 | open | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SJ2 | open | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SJ3 | closed | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SJ4 | reset | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SJ5 | open | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| SJ6 | closed | OLIMEX_Jumpers-FP:SJ | No supported OOMP component family could be inferred. |
| U1 | ATTINY85-20PU | OLIMEX_IC-FP:SO-8_208mil | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/Minibot)
