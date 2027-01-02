# Modules/HAGIWO/Sync LFO/Electronics/Main/HAGIWO Sync LFO Main

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_hagiwo_sync_lfo_main_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mzuelch_cats_eurosynth_hagiwo_sync_lfo_main_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **32 of 50 eligible references (64.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0402_220_pico_farad`](https://oom.lt/electronic_capacitor_0402_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_6_8_nano_farad`](https://oom.lt/electronic_capacitor_0402_6_8_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9, C10, C12, C13 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_13000_ohm`](https://oom.lt/electronic_resistor_0603_13000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_27000_ohm`](https://oom.lt/electronic_resistor_0402_27000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R10, R16, R21 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_300_ohm`](https://oom.lt/electronic_resistor_0402_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R11, R13, R15, R17, R18, R19, R20 | 8 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0402_20000_ohm`](https://oom.lt/electronic_resistor_0402_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | Arduino_Nano_v3.x | Module:Arduino_Nano | No supported OOMP component family could be inferred. |
| C8 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 10u | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| D1 | BAV99,215 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | 1N5819 | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D4 | 1N5819 | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| J1 | UP_Out | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ301M-12 | No supported OOMP component family could be inferred. |
| J2 | CLK In | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ301M-12 | No supported OOMP component family could be inferred. |
| J3 | BP_Inv_Out | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ301M-12 | No supported OOMP component family could be inferred. |
| J4 | BP_Out | Connector_Audio_QingPu:Jack_3.5mm_QingPu_WQP-PJ301M-12 | No supported OOMP component family could be inferred. |
| J5 | Power | CATs_Eurosynth_Specials:Power_2x5_Vertical | No supported OOMP component family could be inferred. |
| P1 | B100K | Potentiometer_THT_Additional:Potentiometer_AlpsAlpine_RK09L1140_wo_Fix | No supported OOMP component family could be inferred. |
| P2 | B100K | Potentiometer_THT_Additional:Potentiometer_AlpsAlpine_RK09L1140 | No supported OOMP component family could be inferred. |
| P3 | B100K | Potentiometer_THT_Additional:Potentiometer_AlpsAlpine_RK09L1140_wo_Fix | No supported OOMP component family could be inferred. |
| P4 | B100K | Potentiometer_THT_Additional:Potentiometer_AlpsAlpine_RK09L1140_wo_Fix | No supported OOMP component family could be inferred. |
| U1 | TL072 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | TL072 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mzuelch/CATs-Eurosynth)
