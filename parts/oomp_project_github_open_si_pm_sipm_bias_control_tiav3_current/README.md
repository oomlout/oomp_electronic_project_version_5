# tiav3_s14420/tiav3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_open_si_pm_sipm_bias_control_tiav3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_open_si_pm_sipm_bias_control_tiav3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 21 eligible references (61.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_1206_2_2_micro_farad`](https://oom.lt/electronic_capacitor_1206_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_330_pico_farad`](https://oom.lt/electronic_capacitor_0402_330_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7, C9 | 3 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_68_ohm`](https://oom.lt/electronic_resistor_0402_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R23 | 1 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SIPM | footprints:S14420 | Component family was inferred, but package size was not. |
| J2 | Conn_Coaxial | Connector_Coaxial:SMB_Jack_Vertical | Component family was inferred, but package size was not. |
| L1 | 0.10uH | Inductor_SMD:L_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 1500nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R1 | 50 | Resistor_SMD:R_0402_1005Metric_Pad0.72x0.64mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 3.3 | Resistor_SMD:R_0402_1005Metric_Pad0.72x0.64mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 5k | Resistor_SMD:R_0402_1005Metric_Pad0.72x0.64mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| U1 | OPA847IDBVT | footprints:OPA847IDBVT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/OpenSiPM/sipm-bias-control)
