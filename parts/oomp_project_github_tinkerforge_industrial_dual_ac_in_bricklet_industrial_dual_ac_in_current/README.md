# hardware/industrial-dual-ac-in

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_industrial_dual_ac_in_bricklet_industrial_dual_ac_in_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_industrial_dual_ac_in_bricklet_industrial_dual_ac_in_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 26 eligible references (38.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_220_pico_farad`](https://oom.lt/electronic_capacitor_0402_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D115 | 1N4007 | kicad-libraries:DO-41 | Component family was inferred, but package size was not. |
| D116 | 1N4007 | kicad-libraries:DO-41 | Component family was inferred, but package size was not. |
| Drill1 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| Drill2 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| Drill3 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| Drill4 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| P1 | CON-SENSOR2 | kicad-libraries:CON-SENSOR2 | No supported OOMP component family could be inferred. |
| P3 | Debug | kicad-libraries:DEBUG_PAD | No supported OOMP component family could be inferred. |
| P4 | Input | kicad-libraries:OQ_8P_230V | No supported OOMP component family could be inferred. |
| R116 | RNF12FTD249K | kicad-libraries:RNF12-2 | Component family was inferred, but package size was not. |
| R118 | RNF12FTD249K | kicad-libraries:RNF12-2 | Component family was inferred, but package size was not. |
| RP1 | 82 | kicad-libraries:4X0402 | PCB pad count or mounting type conflicts with the inferred part. |
| RP105 | 10k | kicad-libraries:4X0603 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | XMC1100 | kicad-libraries:QFN24-4x4mm-0.5mm | No supported OOMP component family could be inferred. |
| U109 | HCPL2731 | kicad-libraries:DIP-8 | No supported OOMP component family could be inferred. |
| VAL | WEEE_7mm | kicad-libraries:WEEE_7mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Tinkerforge/industrial-dual-ac-in-bricklet)
