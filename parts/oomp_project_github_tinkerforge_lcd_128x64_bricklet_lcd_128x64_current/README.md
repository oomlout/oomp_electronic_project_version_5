# hardware/lcd-128x64

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_lcd_128x64_bricklet_lcd_128x64_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_lcd_128x64_bricklet_lcd_128x64_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 33 eligible references (45.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_220_pico_farad`](https://oom.lt/electronic_capacitor_0402_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C12 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6, C11 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R8 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000000_ohm`](https://oom.lt/electronic_resistor_0603_10000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_82_ohm`](https://oom.lt/electronic_resistor_0402_82_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_1206_27_ohm`](https://oom.lt/electronic_resistor_1206_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 0,33uF | kicad-libraries:R0603F | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 100µF/6.3V | kicad-libraries:3528-21 | Component family was inferred, but package size was not. |
| C9 | 2,2uF | kicad-libraries:C0603F | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 2,2uF | kicad-libraries:C0603F | The exact normalized component is not present in the OOMP parts directory. |
| P1 | CON-SENSOR2 | kicad-libraries:CON-SENSOR2 | No supported OOMP component family could be inferred. |
| P2 | Debug | kicad-libraries:DEBUG_PAD | No supported OOMP component family could be inferred. |
| P4 | CON_4Wire_ER-TP028-1 | kicad-libraries:ER-CON04HB-2 | No supported OOMP component family could be inferred. |
| Q1 | 2N7002 | kicad-libraries:SOT23GDS | Component family was inferred, but package size was not. |
| RP1 | 82 | kicad-libraries:4X0402 | PCB pad count or mounting type conflicts with the inferred part. |
| RP2 | 82 | kicad-libraries:4X0402 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | XMC130024 | kicad-libraries:QFN24-4x4mm-0.5mm | No supported OOMP component family could be inferred. |
| U2 | TSC2046E | kicad-libraries:TSSOP16 | No supported OOMP component family could be inferred. |
| U3 | LCD-ERC12864 | kicad-libraries:ERC12864-655_128x64 | No supported OOMP component family could be inferred. |
| U4 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U5 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U6 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U7 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| VAL | WEEE_7mm | kicad-libraries:WEEE_7mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Tinkerforge/lcd-128x64-bricklet)
