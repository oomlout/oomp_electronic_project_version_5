# hw/mjpower-ss/mjpower_ss

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mjbots_power_dist_mjpower_ss_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mjbots_power_dist_mjpower_ss_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 32 eligible references (34.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_27_nano_farad`](https://oom.lt/electronic_capacitor_0603_27_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R9 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_6800_ohm`](https://oom.lt/electronic_resistor_0603_6800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R10 | 2 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SMC5K51A-M3/I | Diode_SMD:D_SMC | Component family was inferred, but package size was not. |
| D2 | LED | LED_SMD:LED_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| D3 | D_Schottky | footprints:TO-277A | Component family was inferred, but package size was not. |
| J2 | Conn_01x04_Pin | footprints:JST_B4B-PH-SM4-TB | Component family was inferred, but package size was not. |
| P1 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P2 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P3 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P4 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P5 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P6 | Conn_01x02_Pin | footprints:XT30UPB-F | No supported OOMP component family could be inferred. |
| P7 | XT90PW-M | footprints:AMASS_XT90PW-M | No supported OOMP component family could be inferred. |
| Q1 | PSMN3R7-100BSEJ | footprints:TRANS_PSMN3R7-100BSEJ | Component family was inferred, but package size was not. |
| Q2 | PSMN3R7-100BSEJ | footprints:TRANS_PSMN3R7-100BSEJ | Component family was inferred, but package size was not. |
| Q3 | PSMN3R7-100BSEJ | footprints:TRANS_PSMN3R7-100BSEJ | Component family was inferred, but package size was not. |
| R3 | R_Shunt_US | footprints:WSL2512_SHUNT | PCB pad count or mounting type conflicts with the inferred part. |
| R6 | 499k 1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 140k 1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| REF** | M2.5_MOUNT | footprints:M2.5_MOUNT | No supported OOMP component family could be inferred. |
| SW1 | SW_SPDT | footprints:SW_G-107-0513 | No supported OOMP component family could be inferred. |
| U1 | TPS2490DGSR | footprints:SOP50P490X110-10N | No supported OOMP component family could be inferred. |
| U2 | ZXTR2005Z | Package_TO_SOT_SMD:SOT-89-3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mjbots/power_dist)
