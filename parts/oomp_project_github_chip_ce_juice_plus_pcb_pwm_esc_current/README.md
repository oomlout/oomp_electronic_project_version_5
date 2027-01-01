# pwm-esc/pwm-esc

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_chip_ce_juice_plus_pcb_pwm_esc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_chip_ce_juice_plus_pcb_pwm_esc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 29 eligible references (44.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C5 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3, D4 | 3 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1000 | Capacitor_THT:CP_Radial_D16.0mm_P7.50mm | Component family was inferred, but package size was not. |
| C3 | 1000u | Capacitor_THT:CP_Radial_D8.0mm_P3.50mm | Component family was inferred, but package size was not. |
| C6 | CP | Capacitor_THT:CP_Radial_D16.0mm_P7.50mm | Component family was inferred, but package size was not. |
| F1 | Fuse | Fuse:Fuse_2920_7451Metric_Pad2.10x5.45mm_HandSolder | Component family was inferred, but package size was not. |
| J1 | PWR | Connector_JST:JST_XH_B02B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J2 | PWM | Connector_JST:JST_XH_B02B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J4 | COOLING | Connector_JST:JST_XH_B02B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | NCV8402ASTT3G | Package_TO_SOT_SMD:SOT-223 | Component family was inferred, but package size was not. |
| RV1 | R_POT_US | Potentiometer_THT:Potentiometer_Vishay_T73YP_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | R_POT_US | Potentiometer_THT:Potentiometer_Vishay_T73YP_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SW_Push | Button_Switch_THT:SW_PUSH_6mm_H5mm | No supported OOMP component family could be inferred. |
| U1 | 4010-fan-ESC | custom-footprints:4010-fan-ESC | No supported OOMP component family could be inferred. |
| U2 | Optocoupler-PS9513-AX | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | LD1117V5 | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U4 | ATtiny85-20PU | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U5 | buck-converter-3A | custom-footprints:Buck-converter-3A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ChipCE/juice-plus-pcb)
