# mozc-dial/board/main/main

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_main_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_google_mozc_devices_main_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **61 of 83 eligible references (73.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 114 other references. The PCB contains 112 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C101 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C102, C103, C104, C105, C106, C107, C108, C109, C110, C111, C112, C113, C114, C115, C116, C117, C118, C119, C120, C121, C202, C203, C204, C205, C206, C207, C208, C212, C302, C303, C304, C305, C306, C307, C308, C312 | 36 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C201, C209, C301, C309 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C210, C211, C310, C311 | 4 | [`electronic_capacitor_0402_20_pico_farad`](https://oom.lt/electronic_capacitor_0402_20_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R203, R204, R303, R304 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R205, R207, R305, R307 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R206, R306 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF1, REF2, REF3 | 3 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U101 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U201, U301 | 2 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J201 | USB_C_Receptacle | Gboard:USBC_24P | Component family was inferred, but package size was not. |
| J301 | USB_C_Receptacle | Gboard:USBC_24P | Component family was inferred, but package size was not. |
| R201 | 27.4 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R202 | 27.4 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R301 | 27.4 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R302 | 27.4 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| SW101 | SW_Push | Gboard:SW_SMD_PUSH | No supported OOMP component family could be inferred. |
| SW201 | SW_Push | Gboard:SW_SMD_PUSH | No supported OOMP component family could be inferred. |
| SW301 | SW_Push | Gboard:SW_SMD_PUSH | No supported OOMP component family could be inferred. |
| U102 | TBD62083AFNG | Package_SO:SSOP-18_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U103 | TBD62083AFNG | Package_SO:SSOP-18_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U104 | 74HC238 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U105 | TBD62083AFNG | Package_SO:SSOP-18_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U106 | 74HC238 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U107 | TBD62083AFNG | Package_SO:SSOP-18_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U108 | 74HC238 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U109 | TBD62083AFNG | Package_SO:SSOP-18_4.4x6.5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U110 | 74HC238 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U202 | W25Q128JVS | Package_SO:SOIC-8_5.3x5.3mm_P1.27mm | No supported OOMP component family could be inferred. |
| U302 | W25Q128JVS | Package_SO:SOIC-8_5.3x5.3mm_P1.27mm | No supported OOMP component family could be inferred. |
| Y201 | 12MHz_GND24 | Crystal:Crystal_SMD_SeikoEpson_TSX3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |
| Y301 | 12MHz_GND24 | Crystal:Crystal_SMD_SeikoEpson_TSX3225-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/google/mozc-devices)
