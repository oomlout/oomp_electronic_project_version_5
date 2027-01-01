# Sound Capture Board/Project1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_project1_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_project1_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 43 eligible references (46.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5, C7, C10, C11 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12, C14, C16 | 3 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C15 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C17 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1500_ohm`](https://oom.lt/electronic_resistor_0603_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C2 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C3 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C4 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C6 | 1000U | Capacitor_SMD:C_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| C8 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C9 | C | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| D5 | SP0502BAHT | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3.2mm_M3_Pad_Via | No supported OOMP component family could be inferred. |
| H2 | MountingHole | MountingHole:MountingHole_3.2mm_M3_Pad_Via | No supported OOMP component family could be inferred. |
| H3 | MountingHole | MountingHole:MountingHole_3.2mm_M3_Pad_Via | No supported OOMP component family could be inferred. |
| H4 | MountingHole | MountingHole:MountingHole_3.2mm_M3_Pad_Via | No supported OOMP component family could be inferred. |
| IC1 | STM32G431KBU6 | ASSETS:QFN50P500X500X60-33N-D | No supported OOMP component family could be inferred. |
| J2 | USB_THT_4085-GF-A_REVA | ASSETS:GCT_USB4085-GF-A_REVA | No supported OOMP component family could be inferred. |
| MK1 | IM69D120 | Sensor_Audio:Infineon_PG-LLGA-5-1 | No supported OOMP component family could be inferred. |
| MK2 | IM69D120 | Sensor_Audio:Infineon_PG-LLGA-5-1 | No supported OOMP component family could be inferred. |
| R6 | R | Resistor_SMD:R_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R7 | R | Resistor_SMD:R_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R8 | R | Resistor_SMD:R_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R9 | R | Resistor_SMD:R_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R10 | R | Resistor_SMD:R_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| U1 | MIC5501-3.0YM5 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| Y1 | Crystal_GND23 | Crystal:Crystal_SMD_TXC_7M-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/embeddedalpha/PCB-Design)
