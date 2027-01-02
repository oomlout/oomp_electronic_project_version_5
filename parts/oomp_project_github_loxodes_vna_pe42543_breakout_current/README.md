# breakouts/pe42543_breakout/pe42543_breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_pe42543_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_pe42543_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 27 eligible references (25.9%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C101, C102, C103 | 3 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R101, R102, R103, R104 | 4 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E101 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E102 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E103 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E104 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E105 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E106 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E107 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| E108 | miter | v:p41mm_miter | No supported OOMP component family could be inferred. |
| J101 | Conn_Coaxial | v:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J102 | Vdd | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| J103 | Vss | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| J104 | V2 | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| J105 | V1 | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| J106 | Conn_Coaxial | v:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J107 | Conn_Coaxial | v:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J108 | Conn_Coaxial | v:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J109 | Conn_Coaxial | v:sw_edge_oshpark_4layer | Component family was inferred, but package size was not. |
| J110 | GND | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| J111 | GND | vna_footprints:TURRET_MILLMAX_2101 | Component family was inferred, but package size was not. |
| U101 | PE42543 | v:RFSW__PE42543A-X | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/loxodes/vna)
