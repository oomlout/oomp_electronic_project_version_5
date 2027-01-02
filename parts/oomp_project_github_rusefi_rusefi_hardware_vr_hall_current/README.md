# VR-Hall/VR-Hall

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_vr_hall_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_vr_hall_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **38 of 49 eligible references (77.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C7, C8 | 6 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C11, C12 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4, D5, D6, D7, D8 | 6 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R13, R14 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7, R8, R9, R10 | 8 | [`electronic_resistor_1206_4700_ohm`](https://oom.lt/electronic_resistor_1206_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R16, R17, R18, R19, R20, R21, R22 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| H1 | MountingHole_Pad | MountingHole:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| H2 | MountingHole_Pad | MountingHole:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| H3 | MountingHole_Pad | MountingHole:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| H4 | MountingHole_Pad | MountingHole:MountingHole_3.2mm_M3_Pad_Via | Component family was inferred, but package size was not. |
| P1 | 33311-24AW-2 | kicad6-libraries:33311-24AW-2 | No supported OOMP component family could be inferred. |
| U1 | MAX9924UAUB+ | Package_SO:MSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | MAX9924UAUB+ | Package_SO:MSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |
| U3 | 74HC2G17GW | hellen-one-common:SOT-363 | No supported OOMP component family could be inferred. |
| U4 | 74LVC2G86 | Package_SO:MSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/rusefi/rusefi-hardware)
