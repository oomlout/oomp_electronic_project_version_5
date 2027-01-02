# sim53x0_breakout/sim53x0_breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zero_phone_zero_phone_mod_pcbs_sim53x0_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zero_phone_zero_phone_mod_pcbs_sim53x0_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 27 eligible references (25.9%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4, C6, C13 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R6 | 3 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C2 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C3 | 100uF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-D_EIA-7343-31_Reflow | Component family was inferred, but package size was not. |
| C5 | 100uF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-D_EIA-7343-31_Reflow | Component family was inferred, but package size was not. |
| C7 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C8 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C9 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C10 | NC | Capacitors_SMD:C_0402_NoSilk | The component value could not be normalized into an OOMP ID. |
| C11 | 10nF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-B_EIA-3528-21_Reflow | Component family was inferred, but package size was not. |
| C12 | 10nF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-B_EIA-3528-21_Reflow | Component family was inferred, but package size was not. |
| J1 | CONN_01X05 | footprints:Pin_Header_Straight_1x05_Pitch2.54mm_SMD | Component family was inferred, but package size was not. |
| J2 | SIM_Card_with_Det | footprints:MICROSIM_6P_SMD_HOLDER | No supported OOMP component family could be inferred. |
| J3 | Conn_01x05 | Connectors_JST:JST_SH_BM04B-SRSS-TB_04x1.00mm_Straight | Component family was inferred, but package size was not. |
| J4 | CONN_01X06 | footprints:Pin_Header_Straight_1x06_Pitch2.54mm_SMD | Component family was inferred, but package size was not. |
| J5 | CONN_COAXIAL | footprints:HRS_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J8 | CONN_COAXIAL | footprints:HRS_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| J9 | CONN_COAXIAL | footprints:HRS_U.FL-R-SMT(01) | Component family was inferred, but package size was not. |
| TP3 | TEST | Pin_Headers:Pin_Header_Straight_1x01_Pitch2.54mm | No supported OOMP component family could be inferred. |
| TP4 | TEST | Pin_Headers:Pin_Header_Straight_1x01_Pitch2.54mm | No supported OOMP component family could be inferred. |
| U1 | SIM5320 | SIM5320:SIM5320 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ZeroPhone/ZeroPhone-Mod-PCBs)
