# Modules/Slim Line/Rectifier SMD/Electronics/Main/Rectifier Main

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_rectifier_main_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_rectifier_main_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 34 eligible references (50.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R5, R6, R8, R9, R10, R11 | 9 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R12 | 3 | [`electronic_resistor_1206_1000_ohm`](https://oom.lt/electronic_resistor_1206_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF/16V | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 10uF/16V | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D2 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D3 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D4 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D5 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D6 | 1N4148WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D7 | 1N5819WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D8 | 1N5819WS | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| J1 | Full Wave | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ324M | No supported OOMP component family could be inferred. |
| J2 | Negative HW | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ324M | No supported OOMP component family could be inferred. |
| J3 | In | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ324M | No supported OOMP component family could be inferred. |
| J4 | Positive HW | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ324M | No supported OOMP component family could be inferred. |
| J5 | Power | CATs_Eurosynth_Specials:Power_2x8_Horizontal | No supported OOMP component family could be inferred. |
| U1 | TL082CDT | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | TL084CDT | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mzuelch/CATs-Eurosynth)
