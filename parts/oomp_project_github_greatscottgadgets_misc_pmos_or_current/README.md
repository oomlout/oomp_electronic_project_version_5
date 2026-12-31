# evaluation-boards/pmos-or/pmos-or

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_misc_pmos_or_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_greatscottgadgets_misc_pmos_or_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **28 of 51 eligible references (54.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7, J8, J9, J10 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R15 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R14, R16, R? | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R10, R11 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9 | 4 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0402_20000_ohm`](https://oom.lt/electronic_resistor_0402_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17, R18 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | D | gsg-modules:SOD128 | Component family was inferred, but package size was not. |
| D2 | D | gsg-modules:SOD128 | Component family was inferred, but package size was not. |
| D3 | 4.7±2% | eval:DFN1006-2 | Component family was inferred, but package size was not. |
| D4 | 4.7±2% | eval:DFN1006-2 | Component family was inferred, but package size was not. |
| D6 | 5.6±2% | eval:DFN1006-2 | Component family was inferred, but package size was not. |
| FB1 | FerriteBead | Inductor_SMD:L_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | IN1 | Connector:Banana_Jack_2Pin | Component family was inferred, but package size was not. |
| J2 | IN2 | Connector:Banana_Jack_2Pin | Component family was inferred, but package size was not. |
| J3 | OUT | Connector:Banana_Jack_2Pin | Component family was inferred, but package size was not. |
| J4 | USB_C_Receptacle_USB2.0 | eval:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| J5 | USB_C_Receptacle_USB2.0 | eval:USB_C_Receptacle_HRO_TYPE-C-31-M-12 | Component family was inferred, but package size was not. |
| J6 | USB_A | eval:USB_A_Kycon_KUSBXHT-SB-AS1N-B30-NF_Horizontal | No supported OOMP component family could be inferred. |
| Q1 | PMOS | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q2 | PMOS | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q3 | 2NMOS | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q4 | 2PNP | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q5 | 2NMOS | Package_TO_SOT_SMD:SOT-363_SC-70-6 | Component family was inferred, but package size was not. |
| Q6 | PMOS | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q7 | PMOS | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| Q? | PMOS | Package_TO_SOT_SMD:SOT-23-3 | Component family was inferred, but package size was not. |
| R12 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R19 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R20 | R | Resistor_SMD:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/greatscottgadgets/misc)
