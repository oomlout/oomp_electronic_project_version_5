# HB-UNI-644-S4-A4/HB-UNI-644-S4-A4

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_644_s4_a4_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexreinert_pcb_hb_uni_644_s4_a4_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 24 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5, R6 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R7, R8 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LL4148 | Diodes_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| D2 | LL4148 | Diodes_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| D3 | LL4148 | Diodes_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| D4 | LL4148 | Diodes_SMD:D_MiniMELF | Component family was inferred, but package size was not. |
| J1 | GPIO | Pin_Headers:Pin_Header_Straight_2x09_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | IN | Connectors_Molex:Molex_SPOX-5267_22-03-5045_04x2.54mm_Straight | Component family was inferred, but package size was not. |
| J3 | OUT | Connectors_Molex:Molex_SPOX-5267_22-03-5055_05x2.54mm_Straight | Component family was inferred, but package size was not. |
| Q1 | BC848 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | BC848 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | BC848 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | BC848 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | ULN2003A | Housings_SOIC:SOIC-16_3.9x9.9mm_Pitch1.27mm | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexreinert/PCB)
