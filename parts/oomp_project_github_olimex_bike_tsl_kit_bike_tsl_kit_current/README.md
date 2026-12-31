# HARDWARE/Bike-TSL-Kit.Rev-A/Bike-TSL-Kit_RevA

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_bike_tsl_kit_bike_tsl_kit_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_olimex_bike_tsl_kit_bike_tsl_kit_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 50 eligible references (56.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R13, R14, R17, R19, R21, R23 | 11 | [`electronic_resistor_1206_220_ohm`](https://oom.lt/electronic_resistor_1206_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11, R12, R15, R16, R18, R20, R22, R24 | 13 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BH311P | OLIMEX_Connectors-FP:BATTERY-1xAA | No supported OOMP component family could be inferred. |
| D1 | 1N5822_SS34_SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| D2 | 1N5822_SS34_SMA | OLIMEX_Diodes-FP:SMA-KA | Component family was inferred, but package size was not. |
| L1 | NRS4018T4R7MDGJ | OLIMEX_RLC-FP:CD43 | No supported OOMP component family could be inferred. |
| LED1 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED2 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED3 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED4 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED5 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED6 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED7 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED8 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED9 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| LED10 | LED | OLIMEX_LEDs-FP:LED-10mm-PTH-KA | Component family was inferred, but package size was not. |
| MountingHole* | Mounting_hole_3.3mm | OLIMEX_Other-FP:Mounting_hole_3.3mm | Component family was inferred, but package size was not. |
| TESTPAD1 | TESTPAD | OLIMEX_TestPoints-FP:TP_SMD_10.00x3.00mm | No supported OOMP component family could be inferred. |
| TESTPAD2 | TESTPAD | OLIMEX_TestPoints-FP:TP_SMD_10.00x3.00mm | No supported OOMP component family could be inferred. |
| TESTPAD3 | TESTPAD | OLIMEX_TestPoints-FP:TP_SMD_10.00x3.00mm | No supported OOMP component family could be inferred. |
| U1 | LM339D | OLIMEX_IC-FP:SOIC-14_150mil | No supported OOMP component family could be inferred. |
| U2 | BL8536CB3TR33 | OLIMEX_Transistors-FP:SOT89 | Component family was inferred, but package size was not. |
| U3 | LM339D | OLIMEX_IC-FP:SOIC-14_150mil | No supported OOMP component family could be inferred. |
| U4 | LM339D | OLIMEX_IC-FP:SOIC-14_150mil | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OLIMEX/Bike-TSL-Kit)
