# schematics/tube-board/vumeter-schematics

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wyager_vumeter_vumeter_schematics_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wyager_vumeter_vumeter_schematics_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 49 eligible references (30.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C_decouple1, C_pwm1, C_pwm2, C_pwm3, C_pwm4 | 5 | [`electronic_capacitor_1206_100_nano_farad`](https://oom.lt/electronic_capacitor_1206_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C_pwr1, C_pwr2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6, J7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R_Sense1, R_Sense2, R_Sense3, R_Sense4 | 4 | [`electronic_resistor_1206_330_ohm`](https://oom.lt/electronic_resistor_1206_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | MountingHole_Pad | MountingHole:MountingHole_2.7mm_M2.5_ISO14580_Pad | Component family was inferred, but package size was not. |
| H2 | MountingHole_Pad | MountingHole:MountingHole_2.7mm_M2.5_ISO14580_Pad | Component family was inferred, but package size was not. |
| H3 | MountingHole_Pad | MountingHole:MountingHole_2.7mm_M2.5_ISO14580_Pad | Component family was inferred, but package size was not. |
| H4 | MountingHole_Pad | MountingHole:MountingHole_2.7mm_M2.5_ISO14580_Pad | Component family was inferred, but package size was not. |
| J1 | SWD | vumeter:PinHeader_2x05_P1.27mm_Vertical-smallholes | Component family was inferred, but package size was not. |
| JP1 | HV Bridge | Resistor_SMD:R_1206_3216Metric | No supported OOMP component family could be inferred. |
| JP2 | HV_pwr | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| N1 | IN-13 | vumeter:fixed-IN-13-footprint-wide-sockets | No supported OOMP component family could be inferred. |
| N2 | IN-13 | vumeter:fixed-IN-13-footprint-wide-sockets | No supported OOMP component family could be inferred. |
| N3 | IN-13 | vumeter:fixed-IN-13-footprint-wide-sockets | No supported OOMP component family could be inferred. |
| N4 | IN-13 | vumeter:fixed-IN-13-footprint-wide-sockets | No supported OOMP component family could be inferred. |
| Q1 | MJE340 | vumeter:TO-126-3_Vertical-HV | Component family was inferred, but package size was not. |
| Q2 | MJE340 | vumeter:TO-126-3_Vertical-HV | Component family was inferred, but package size was not. |
| Q3 | MJE340 | vumeter:TO-126-3_Vertical-HV | Component family was inferred, but package size was not. |
| Q4 | MJE340 | vumeter:TO-126-3_Vertical-HV | Component family was inferred, but package size was not. |
| R_adj1 | 3266X >1k | Potentiometer_THT:Potentiometer_Bourns_3266X_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| R_adj2 | 3266X >1k | Potentiometer_THT:Potentiometer_Bourns_3266X_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| R_adj3 | 3266X >1k | Potentiometer_THT:Potentiometer_Bourns_3266X_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| R_adj4 | 3266X >1k | Potentiometer_THT:Potentiometer_Bourns_3266X_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| R_Cathode1 | 550k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| R_Cathode2 | 550k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| R_Cathode3 | 550k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| R_Cathode4 | 550k | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| R_pwm1 | 5k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R_pwm2 | 5k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R_pwm3 | 5k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R_pwm4 | 5k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | LM358 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | ATSAMD11C14 | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | LM1117-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U4 | LM358 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U5 | NCH8200HV | vumeter:NCH8200HV | No supported OOMP component family could be inferred. |
| U6 | NCH8200HV | vumeter:NCH8200HV | No supported OOMP component family could be inferred. |
| U7 | TPS2281DBVR | Package_TO_SOT_SMD:SOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wyager/vumeter)
