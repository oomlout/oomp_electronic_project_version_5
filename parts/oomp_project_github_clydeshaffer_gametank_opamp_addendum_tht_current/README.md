# Hardware/Audio/opamp-addendum-tht

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_clydeshaffer_gametank_opamp_addendum_tht_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_clydeshaffer_gametank_opamp_addendum_tht_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 25 eligible references (32.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8 | 8 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 104 | C050-024X044 | Component family was inferred, but package size was not. |
| C2 | 104 | C050-024X044 | Component family was inferred, but package size was not. |
| C3 | 104 | C050-024X044 | Component family was inferred, but package size was not. |
| C4 | 104 | C050-024X044 | Component family was inferred, but package size was not. |
| GND0 | WIREPAD3,17/1,3 | 3,17_1,3 | No supported OOMP component family could be inferred. |
| R1 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 3k3 | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R6 | 3k3 | 0207_10 | Component family was inferred, but package size was not. |
| R7 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| R8 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R9 | 3k3 | 0207_10 | Component family was inferred, but package size was not. |
| R10 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R11 | 10k | 0207_10 | Component family was inferred, but package size was not. |
| R12 | 3k3 | 0207_10 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/clydeshaffer/gametank)
