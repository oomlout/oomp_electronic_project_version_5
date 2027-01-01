# Audio_amp_mic/Poncho EDU CIAA Amp Audio

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ciaa_ponchos_poncho_edu_ciaa_amp_audio_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ciaa_ponchos_poncho_edu_ciaa_amp_audio_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 26 eligible references (34.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_1206_1_micro_farad`](https://oom.lt/electronic_capacitor_1206_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_100_pico_farad`](https://oom.lt/electronic_capacitor_1206_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_1206_47000_ohm`](https://oom.lt/electronic_resistor_1206_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_1206_560_ohm`](https://oom.lt/electronic_resistor_1206_560_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_1206_1000_ohm`](https://oom.lt/electronic_resistor_1206_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_1206_15000_ohm`](https://oom.lt/electronic_resistor_1206_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_1206_10_ohm`](https://oom.lt/electronic_resistor_1206_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_1206_0_ohm`](https://oom.lt/electronic_resistor_1206_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100 uF | footprints:Kemet_ESH106M050AC3AA | Component family was inferred, but package size was not. |
| C2 | 22 uF | footprints:Kemet_ESH106M050AC3AA | Component family was inferred, but package size was not. |
| C3 | 0,022 uF | Capacitors_SMD:C_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 10 uF | footprints:Kemet_ESH106M050AC3AA | Component family was inferred, but package size was not. |
| C7 | 10 uF | footprints:Kemet_ESH106M050AC3AA | Component family was inferred, but package size was not. |
| C8 | 0,047 uF | Capacitors_SMD:C_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 270 uF | footprints:C_Kemet_ESY277M063AL3AA | Component family was inferred, but package size was not. |
| J1 | JACK_2P | footprints:Conector_mini_Plug | No supported OOMP component family could be inferred. |
| P1 | CONN_01X02 | Connect:bornier2 | No supported OOMP component family could be inferred. |
| R1 | 4,7k | footprints:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 4,7k | footprints:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 4,7k | footprints:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| RV1 | 20k | footprints:POT_20K_0.25W_Bourns_3310C | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | 10 k | footprints:POT_20K_0.25W_Bourns_3310C | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LM741 | footprints:LM741_Texas_Instruments | No supported OOMP component family could be inferred. |
| U2 | LM386 | footprints:LM741_Texas_Instruments | No supported OOMP component family could be inferred. |
| XA1 | Conn_Poncho2P_2x_20x2 | footprints:Conn_Poncho_Derecha | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ciaa/Ponchos)
