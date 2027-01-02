# modules/camera/camera

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pulseopen_pulse_phone_camera_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_pulseopen_pulse_phone_camera_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 54 eligible references (27.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C17 | 7 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R11 | 2 | [`electronic_resistor_0201_4700_ohm`](https://oom.lt/electronic_resistor_0201_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R6, R10 | 5 | [`electronic_resistor_0201_10000_ohm`](https://oom.lt/electronic_resistor_0201_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0201_33_ohm`](https://oom.lt/electronic_resistor_0201_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C10 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C11 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C13 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C16 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C18 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C19 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C20 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| C21 | 100nF | Capacitor_SMD:C_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | DF40C-34DP-0.4V(51) | Connector_Hirose_DF40:Hirose_DF40C-34DP-0.4V_2x17-1MP_P0.4mm | Component family was inferred, but package size was not. |
| J2 | AXK724147G | PulseModules:Panasonic_AXK724147G | No supported OOMP component family could be inferred. |
| R5 | 52k3 | Resistor_SMD:R_0201_0603Metric | The exact normalized component is not present in the OOMP parts directory. |
| TP1 | 3V3 | Camera:Probe | No supported OOMP component family could be inferred. |
| TP2 | BAT | Camera:Probe | No supported OOMP component family could be inferred. |
| TP3 | DOVDD | Camera:Probe | No supported OOMP component family could be inferred. |
| TP4 | AVDD | Camera:Probe | No supported OOMP component family could be inferred. |
| TP5 | DVDD | Camera:Probe | No supported OOMP component family could be inferred. |
| TP6 | EXT15 | Camera:Probe | No supported OOMP component family could be inferred. |
| TP8 | AF_VCC | Camera:Probe | No supported OOMP component family could be inferred. |
| TP9 | RESET_N | Camera:Probe | No supported OOMP component family could be inferred. |
| TP10 | PWDN | Camera:Probe | No supported OOMP component family could be inferred. |
| TP14 | GND | Camera:Probe | No supported OOMP component family could be inferred. |
| U1 | LP5907SNX-1.8/NOPB | Camera:LP5907_X2SON | No supported OOMP component family could be inferred. |
| U2 | LP5907SNX-2.8/NOPB | Camera:LP5907_X2SON | No supported OOMP component family could be inferred. |
| U3 | LP5907SNX-2.8/NOPB | Camera:LP5907_X2SON | No supported OOMP component family could be inferred. |
| U4 | TPS3808G18DRVR | Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm | No supported OOMP component family could be inferred. |
| U5 | TPS3808G01DRVR | Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm | No supported OOMP component family could be inferred. |
| U6 | TPS3808G18DRVR | Package_SON:WSON-6-1EP_2x2mm_P0.65mm_EP1x1.6mm | No supported OOMP component family could be inferred. |
| U7 | SN74LVC1G14DRLR | Package_TO_SOT_SMD:Texas_R-PDSO-N5_DRL-5 | No supported OOMP component family could be inferred. |
| U8 | TCA9406DCUR | Package_SO:VSSOP-8_2.3x2mm_P0.5mm | No supported OOMP component family could be inferred. |
| U9 | SN74LVC1G17DRLR | Package_TO_SOT_SMD:Texas_R-PDSO-N5_DRL-5 | No supported OOMP component family could be inferred. |
| U10 | SN74LVC1G17DRLR | Package_TO_SOT_SMD:Texas_R-PDSO-N5_DRL-5 | No supported OOMP component family could be inferred. |
| U11 | SN74LVC1G08DRLR | Package_TO_SOT_SMD:Texas_R-PDSO-N5_DRL-5 | No supported OOMP component family could be inferred. |
| Y1 | SIT8008BI-11-18N-24.000000 | Oscillator:Oscillator_SMD_SiT_PQFN-4Pin_2.5x2.0mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/pulseopen/PulsePhone)
