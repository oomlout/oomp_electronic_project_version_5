# PCBDesigns/DMM_KiCAD_V4_UnoSpecific/DMM_KiCAD_V4_UnoSpecific

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_oihdesigns_micro_dmm_dmm_ki_cad_uno_specific_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_oihdesigns_micro_dmm_dmm_ki_cad_uno_specific_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 54 eligible references (40.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 63 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| R1, R18, R19 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R9, R11, R17 | 4 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0805_22000_ohm`](https://oom.lt/electronic_resistor_0805_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0805_1000000_ohm`](https://oom.lt/electronic_resistor_0805_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0805_15000_ohm`](https://oom.lt/electronic_resistor_0805_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED | LED_SMD:LED_Luminus_MP-3030-1100_3.0x3.0mm | Component family was inferred, but package size was not. |
| J4 | Out to Screen | Connector_PinSocket_2.54mm:PinSocket_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Barrel_Jack | Connector_BarrelJack:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| J9 | Barrel_Jack | Connector_BarrelJack:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| J10 | I_Input | Connector_PinSocket_2.54mm:PinSocket_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J11 | Conn_01x02_Pin | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J12 | Conn_01x02_Pin | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | MMBT3904 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | AO3400A MOSFET | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | AO3400A MOSFET | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R2 | 500 | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 62.0 | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 499.0K | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 499.0K | Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| RN1 | 10k x4 | Library:RESCAXS127P508X320X70-8N | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 1K x4 | Library:RESCAXS127P508X320X70-8N | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RV1 | 06TR4FA103DPR | Potentiometer_SMD:Potentiometer_ACP_CA6-VSMD_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | R_Potentiometer_US | Potentiometer_SMD:Potentiometer_ACP_CA6-VSMD_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SW_Push | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | No supported OOMP component family could be inferred. |
| SW3 | SW_Push | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | No supported OOMP component family could be inferred. |
| U1 | RFM-0505S | Converter_DCDC:Converter_DCDC_TRACO_TEA1-xxxx_THT | No supported OOMP component family could be inferred. |
| U2 | ADuM1200AR | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | ADuM1200AR | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | ISO1540 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | LM317_TO-220 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U6 | LM4040DBZ-5 | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U7 | IX4426N | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U8 | MAX1683 | Package_TO_SOT_SMD:SOT-23-5_HandSoldering | No supported OOMP component family could be inferred. |
| U9 | IX4426N | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U10 | LM4040DBZ-2.5 | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U11 | ADS1115IDGS | Package_SO:TSSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/oihdesigns/Micro-DMM)
