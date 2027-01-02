# kicad/sk532-verticals/sk532-verticals

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk532_verticals_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk532_verticals_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 41 eligible references (63.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0805_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R14, R15 | 4 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_470000_ohm`](https://oom.lt/electronic_resistor_0603_470000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R106 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R16 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R17 | 2 | [`electronic_resistor_0603_1200_ohm`](https://oom.lt/electronic_resistor_0603_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_logic_comparator_soic_8_lm393`](https://oom.lt/electronic_ic_logic_comparator_soic_8_lm393) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB3 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FB4 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_01x03 | Connector_Molex:Molex_PicoBlade_53398-0371_1x03-1MP_P1.25mm_Vertical | Component family was inferred, but package size was not. |
| J3 | cv-2 | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J4 | sync | Connector_Molex:Molex_PicoBlade_53398-0471_1x04-1MP_P1.25mm_Vertical | Component family was inferred, but package size was not. |
| J5 | cv-1 | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J6 | out | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J7 | inv-out | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| N1 | Housing_Pad | synkie_frontplate_footprints:Frontplate_10mm | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| RV1 | 50k | Potentiometer_SMD:Potentiometer_Bourns_3314J_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | 74HC00 | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | NE5532 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
