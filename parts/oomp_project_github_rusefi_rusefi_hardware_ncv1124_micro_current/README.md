# ncv1124-micro/ncv1124-micro

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_ncv1124_micro_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_ncv1124_micro_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 24 eligible references (62.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_22_nano_farad`](https://oom.lt/electronic_capacitor_0603_22_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3, D4 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_60_volt_2n7002) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| R1, R12, R13, R14 | 4 | [`electronic_resistor_0603_3000_ohm`](https://oom.lt/electronic_resistor_0603_3000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_24000_ohm`](https://oom.lt/electronic_resistor_0603_24000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_39_ohm`](https://oom.lt/electronic_resistor_0603_39_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | NCV1124 | Package_SO:SO-8_3.9x4.9mm_P1.27mm | Component family was inferred, but package size was not. |
| R2 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 22k | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/rusefi/rusefi-hardware)
