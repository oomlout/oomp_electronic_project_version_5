# Electronics/AudioHAT/AudioHAT

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ralim_pi_play_audio_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ralim_pi_play_audio_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 43 eligible references (51.2%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C101, C102, C106, C107, C110, C111, C112, C113, C114, C115, C116, C117, C118, C119 | 14 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C103, C104, C105 | 3 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R101, R102, R103, R104, R107 | 5 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C108 | - | Capacitors_SMD:C_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C109 | - | Capacitors_SMD:C_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| J101 | RaspberryPi | Pin_Headers:Pin_Header_Straight_2x20 | Component family was inferred, but package size was not. |
| J102 | JACK_TRS_6PINS | Connect:PJ311_6pin_3.5mm_SMD_Jack | No supported OOMP component family could be inferred. |
| JP101 | Jumper_NO_Small | Resistors_SMD:R_0603_HandSoldering | No supported OOMP component family could be inferred. |
| P101 | CONN_01X01 | Mounting_Holes:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| P102 | CONN_01X01 | Mounting_Holes:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| P103 | CONN_01X01 | Mounting_Holes:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| P104 | CONN_01X01 | Mounting_Holes:MountingHole_2.5mm_Pad_Via | Component family was inferred, but package size was not. |
| R105 | 4k | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R106 | 4k | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| U101 | PCM5122 | Housings_SSOP:TSSOP-28_4.4x9.7mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| U102 | 24C16 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U103 | TPA6139A2 | Housings_SSOP:TSSOP-14_4.4x5mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| U104 | LD3985G | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| W101 | CLK | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W102 | 3.3V | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W103 | L | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W104 | R | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| X101 | 24.576MHz | crystals:Crystal_SMD_7050_4Pads | No supported OOMP component family could be inferred. |
| X102 | 22.5792MHz | crystals:Crystal_SMD_7050_4Pads | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Ralim/PiPlay)
