# kicad/sk561-light2cv/sk561-light2cv

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk561_light2cv_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk561_light2cv_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 29 eligible references (27.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 41 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C5, C6 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_560_ohm`](https://oom.lt/electronic_resistor_0805_560_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10u | synkie_footprints:CP_EIA-3528-21_Kemet-B_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| C3 | 10u | synkie_footprints:CP_EIA-3528-21_Kemet-B_Pad1.50x2.35mm_HandSolder | Component family was inferred, but package size was not. |
| FB1 | Ferrite_Bead | synkie_footprints:L_1206_3216Metric_Pad1.42x1.75mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_01x03 | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | switch | synkie_footprints:Molex_KK-254_AE-6410-02A_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Conn_01x01 | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J5 | Conn_01x01 | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J6 | Conn_01x01 | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J7 | Conn_01x01 | synkie_footprints:Solderpad_1mm | Component family was inferred, but package size was not. |
| J8 | int | anyma_footprints:smd-4pin | Component family was inferred, but package size was not. |
| J9 | Conn_01x04 | anyma_footprints:smd-4pin | Component family was inferred, but package size was not. |
| RV1 | R_POT | synkie_footprints:Potentiometer_Alps_RK09L_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | R_POT | synkie_footprints:Potentiometer_Alps_RK09L_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | R_POT | synkie_footprints:Potentiometer_Alps_RK09L_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| RV4 | R_POT | synkie_footprints:Potentiometer_Alps_RK09L_Single_Horizontal | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | AZ1117-3.3 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U2 | ATmega88-20AU | Package_QFP:TQFP-32_7x7mm_P0.8mm | No supported OOMP component family could be inferred. |
| U3 | ADR510 | synkie_footprints:SOT-23 | No supported OOMP component family could be inferred. |
| U4 | MAX5741 | Package_SO:MSOP-10_3x3mm_P0.5mm | No supported OOMP component family could be inferred. |
| U5 | VEML3328 | anyma_footprints:VEML3328SL | No supported OOMP component family could be inferred. |
| U7 | AnymaISP | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
