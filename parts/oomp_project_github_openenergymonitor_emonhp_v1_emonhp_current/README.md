# hardware/emonhp_v1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_openenergymonitor_emonhp_v1_emonhp_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_openenergymonitor_emonhp_v1_emonhp_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 19 eligible references (36.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C23 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C10 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R39 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R41 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R43 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | CONN_03SCREW | emonhp_v1:SCREWTERMINAL-3.5MM-3 | Component family was inferred, but package size was not. |
| CN2 | CONN_03SCREW | emonhp_v1:SCREWTERMINAL-3.5MM-3 | Component family was inferred, but package size was not. |
| CN3 | CONN_03SCREW | emonhp_v1:SCREWTERMINAL-3.5MM-3 | Component family was inferred, but package size was not. |
| IC1 | CH32V003J4M6 | emonhp_v1:SOIC127P600X155-8N | No supported OOMP component family could be inferred. |
| J1 | 455-1750-1-ND | emonhp_v1:1X03 | Component family was inferred, but package size was not. |
| J7 | CONN_04PTH | emonhp_v1:1X04 | Component family was inferred, but package size was not. |
| JP5 | PINHD-1X13_BIG | emonhp_v1:1X13-BIG | No supported OOMP component family could be inferred. |
| JP6 | PINHD-1X13_BIG | emonhp_v1:1X13-BIG | No supported OOMP component family could be inferred. |
| RFM69 | RFM12B/69CW | emonhp_v1:RFM12B_69CW | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | 2-1825910-7 | emonhp_v1:218259107 | No supported OOMP component family could be inferred. |
| SMA0 | SMACONNECTOR | emonhp_v1:SMA90_DIP | No supported OOMP component family could be inferred. |
| USB0 | CSP-USC16-TR | emonhp_v1:VALCON_CSP-USC16-TR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/openenergymonitor/emonhp_v1)
