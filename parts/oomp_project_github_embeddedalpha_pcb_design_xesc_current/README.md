# XESC v1/XESC

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_xesc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_embeddedalpha_pcb_design_xesc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **51 of 93 eligible references (54.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 62 other references. The PCB contains 93 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10, C11, C12, C13, C16, C17, C19, C20, C21, C22 | 13 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6 | 3 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14, C15, C18 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D7 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D8 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R24 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R12, R13, R14, R26 | 6 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8, R9, R10, R11, R15, R16, R17, R18, R19, R20, R21, R22, R23, R27, R28 | 17 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C23 | 100N | Capacitor_THT:CP_Radial_D25.0mm_P10.00mm_SnapIn | Component family was inferred, but package size was not. |
| C24 | 100N | Capacitor_THT:CP_Radial_D25.0mm_P10.00mm_SnapIn | Component family was inferred, but package size was not. |
| C25 | C_Small | Capacitor_SMD:C_0201_0603Metric | The component value could not be normalized into an OOMP ID. |
| D1 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D2 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D3 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D9 | D_Zener_Small | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D10 | SP0504BAHT | Package_TO_SOT_SMD:SOT-23-5 | Component family was inferred, but package size was not. |
| D11 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D12 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D13 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D14 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D15 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D16 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D17 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D18 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D19 | D_TVS | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D20 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D21 | DIODE | Diode_SMD:D_0603_1608Metric_Pad1.05x0.95mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| F1 | Fuse | Diode_SMD:D_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| H1 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| H2 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| H3 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| IC1 | STM32G473CEU6 | ASSETS:STM32G47CEU6x | No supported OOMP component family could be inferred. |
| J1 | PHASE A | ASSETS:PAD_7X6.75 | Component family was inferred, but package size was not. |
| J2 | PHASE A | ASSETS:PAD_7X6.75 | Component family was inferred, but package size was not. |
| J3 | PHASE A | ASSETS:PAD_7X6.75 | Component family was inferred, but package size was not. |
| J4 | PWR_IN | ASSETS:PAD_7X6.75 | Component family was inferred, but package size was not. |
| J5 | GND | ASSETS:PAD_7X6.75 | Component family was inferred, but package size was not. |
| J6 | UART | Connector_JST:JST_PH_S4B-PH-K_1x04_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J7 | SWD | ASSETS:SWD_PINS | Component family was inferred, but package size was not. |
| L1 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| L2 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| L3 | IRFR3504ZPbF | Package_TO_SOT_SMD:TO-252-2 | No supported OOMP component family could be inferred. |
| L4 | L_Small | Inductor_SMD:L_Bourns_SRR1260 | No supported OOMP component family could be inferred. |
| Q1 | QM6015D | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| R25 | R_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| U1 | IR2101 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | IR2101 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | IR2101 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | ADP2302ARDZ-3.3 | Package_SO:SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.29x3mm | No supported OOMP component family could be inferred. |
| Y1 | 20MHz | Crystal:Crystal_SMD_SeikoEpson_FA238-4Pin_3.2x2.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/embeddedalpha/PCB-Design)
