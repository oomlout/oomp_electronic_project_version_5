# hardware/Sensor_Board/Sensor_Board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_pwncube_sensor_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_pwncube_sensor_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **36 of 53 eligible references (67.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 66 other references. The PCB contains 75 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C7, C9, C10, C13, C14 | 9 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C11 | 2 | [`electronic_capacitor_0402_47_pico_farad`](https://oom.lt/electronic_capacitor_0402_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C43 | 2 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C19, C20, C21 | 4 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C15, C17 | 2 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C18, C22, C31 | 4 | [`electronic_capacitor_0402_3_3_pico_farad`](https://oom.lt/electronic_capacitor_0402_3_3_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L2, L4 | 2 | [`electronic_inductor_0603_47_nano_henry`](https://oom.lt/electronic_inductor_0603_47_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R7, R8 | 4 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Antenna | FlatSat:SMA_EDGE | Component family was inferred, but package size was not. |
| J2 | Antenna | FlatSat:SMA_EDGE | Component family was inferred, but package size was not. |
| J3 | Sensors | Connector_PinHeader_2.54mm:PinHeader_2x20_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| L1 | 9.1nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 15uH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| L5 | 9.1nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| L7 | 15uH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | ICM-42670-P | Package_LGA:LGA-14_3x2.5mm_P0.5mm_LayoutBorder3x4y | No supported OOMP component family could be inferred. |
| U2 | SX1262IMLTRT | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.65x2.65mm | No supported OOMP component family could be inferred. |
| U3 | 0900FM15D0039 | FlatSat:0900FM15D0039E | No supported OOMP component family could be inferred. |
| U4 | BME280 | Package_LGA:Bosch_LGA-8_2.5x2.5mm_P0.65mm_ClockwisePinNumbering | No supported OOMP component family could be inferred. |
| U5 | PE42421 | Package_TO_SOT_SMD:SOT-363_SC-70-6 | No supported OOMP component family could be inferred. |
| U9 | 0900FM15D0039 | FlatSat:0900FM15D0039E | No supported OOMP component family could be inferred. |
| U10 | PE42421 | Package_TO_SOT_SMD:SOT-363_SC-70-6 | No supported OOMP component family could be inferred. |
| U12 | SX1262IMLTRT | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.65x2.65mm | No supported OOMP component family could be inferred. |
| Y1 | 32Mhz | Crystal:Crystal_SMD_2520-4Pin_2.5x2.0mm | Component family was inferred, but package size was not. |
| Y4 | 32Mhz | Crystal:Crystal_SMD_2520-4Pin_2.5x2.0mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/PWNCUBE)
