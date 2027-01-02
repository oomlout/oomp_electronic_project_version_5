# tiav3_s14160/kicad/tiav3_s14160

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_open_si_pm_sipm_bias_control_tiav3_s14160_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_open_si_pm_sipm_bias_control_tiav3_s14160_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **14 of 22 eligible references (63.6%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_1206_2_2_micro_farad`](https://oom.lt/electronic_capacitor_1206_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_120_pico_farad`](https://oom.lt/electronic_capacitor_0402_120_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C9 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L1 | 1 | [`electronic_inductor_0603_33_nano_henry`](https://oom.lt/electronic_inductor_0603_33_nano_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_68_ohm`](https://oom.lt/electronic_resistor_0402_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | S14160-30 | footprints:S14160-30 | Component family was inferred, but package size was not. |
| J2 | Conn_Coaxial | Connector_Coaxial:SMB_Jack_Vertical | Component family was inferred, but package size was not. |
| L2 | 560nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R1 | 50 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 3.0 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 5k | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| R23 | 30 | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | OPA847IDBVT | footprints:OPA847IDBVT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OpenSiPM/sipm-bias-control)
