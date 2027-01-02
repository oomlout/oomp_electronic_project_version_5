# kicad/sk128-divide/sk128-divide

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk128_divide_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk128_divide_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **57 of 89 eligible references (64.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 91 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C7, C9 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4, D5, D6, D7, D8, D9, D10 | 10 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R7 | 3 | [`electronic_resistor_0603_12000_ohm`](https://oom.lt/electronic_resistor_0603_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R14, R15, R16, R18, R19, R21, R22, R24, R25, R27, R28, R30, R31, R33, R34, R36, R37, R39, R40, R42 | 21 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10, R13, R17, R20, R23, R26, R29, R32, R35, R38, R41 | 12 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R43 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D11 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | Ferrite_Bead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Power | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J2 | Clock In | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J3 | Clock In | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J4 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J5 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J6 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J7 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J8 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J9 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J10 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J11 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J12 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J13 | OUT | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J15 | Conn_01x03 | Connector_Molex:Molex_PicoBlade_53398-0371_1x03-1MP_P1.25mm_Vertical | Component family was inferred, but package size was not. |
| N1 | Housing_Pad | synkie_frontplate_footprints:Frontplate_20mm | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q5 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q6 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q7 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q8 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q9 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q10 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | CJ | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U2 | TLV3201 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U3 | 4040 | Package_SO:SOIC-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | LMV7219M5 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
