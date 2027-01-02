# kicad/sk003a-outbasic/sk003a-outbasic

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk003a_outbasic_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk003a_outbasic_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 30 eligible references (66.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C7 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0603_12000_ohm`](https://oom.lt/electronic_resistor_0603_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R13 | 7 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_5600_ohm`](https://oom.lt/electronic_resistor_0603_5600_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_27000_ohm`](https://oom.lt/electronic_resistor_0603_27000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D2 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D4 | SM4007PL | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| J1 | Conn_01x14 | synkie_footprints:SYNKIE-BUS.v3 | Component family was inferred, but package size was not. |
| J2 | Video-Out | Anyma06:BNC_Aliexpress | Component family was inferred, but package size was not. |
| Q1 | BC857BS | synkie_footprints:SOT-363_SC-70-6_Handsoldering | Component family was inferred, but package size was not. |
| U1 | LMH6643 | Package_SO:VSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U2 | LMH6643 | Package_SO:VSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U3 | DG419LEDY | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
