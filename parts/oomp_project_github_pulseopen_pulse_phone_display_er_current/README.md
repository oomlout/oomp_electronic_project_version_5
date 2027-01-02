# modules/display_er/display_er

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pulseopen_pulse_phone_display_er_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pulseopen_pulse_phone_display_er_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 23 eligible references (56.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C8, C9 | 4 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6, C7 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0540T1G | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| J1 | FH34SRJ-30S-0.5SH(50) | PulseModules:Hirose_FH34SRJ-30S-0.5SH_1x30-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | FH34SRJ-30S-0.5SH(50) | PulseModules:Hirose_FH34SRJ-30S-0.5SH_1x30-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | FH34SRJ-6S-0.5SH(50) | PulseModules:Hirose_FH34SRJ-6S-0.5SH_1x06-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |
| L1 | 22uH | Inductor_SMD:L_Coilcraft_LPS4018 | Component family was inferred, but package size was not. |
| R3 | 6R65 1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | TPS7A2030PDBVR | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | SN74LVC1G34DBVR | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U3 | TXS0104EPWR | Package_SO:TSSOP-14_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| U4 | TPS61160DRVR | Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/pulseopen/PulsePhone)
