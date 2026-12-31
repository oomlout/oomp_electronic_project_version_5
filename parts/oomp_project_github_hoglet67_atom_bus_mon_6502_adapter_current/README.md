# kicad/6502/v1/6502_adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hoglet67_atom_bus_mon_6502_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hoglet67_atom_bus_mon_6502_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **38 of 57 eligible references (66.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 58 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12 | 12 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C14 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LK1, P3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LK2, LK3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R15, R16, R17, R18, R19, R20 | 12 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9 | 3 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11, R12, R13, R14 | 5 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C15 | 0 | Capacitor_SMD:C_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| D4 | PMEG3010BEA | Diode_SMD:D_SOD-323_HandSoldering | Component family was inferred, but package size was not. |
| D5 | PMEG3010BEA | Diode_SMD:D_SOD-323_HandSoldering | Component family was inferred, but package size was not. |
| P1 | Conn_02x20_Odd_Even | Connector_PinSocket_2.54mm:PinSocket_2x20_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| P2 | Conn_02x20_Odd_Even | Connector_PinSocket_2.54mm:PinSocket_2x20_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| SW1 | SW_Push | footprints:SW_Tactile_SKHH_Angled | Component family was inferred, but package size was not. |
| SW2 | SW_Push | footprints:SW_Tactile_SKHH_Angled | Component family was inferred, but package size was not. |
| U1 | WD65C02 | footprints:dip40_smt_header | No supported OOMP component family could be inferred. |
| U2 | 74LVC4245 | footprints:SOIC-24W_7.5x15.4mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | 74LVC4245 | footprints:SOIC-24W_7.5x15.4mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U4 | 74LVC4245 | footprints:SOIC-24W_7.5x15.4mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U5 | 74LVC4245 | footprints:SOIC-24W_7.5x15.4mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U6 | 74LVC4245 | footprints:SOIC-24W_7.5x15.4mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U7 | 74LV1T125 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U8 | 74LV1T125 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U9 | 74LV1T125 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/hoglet67/AtomBusMon)
