# eagle/sk580-cv-motors/sk580-cv-motors

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk580_cv_motors_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk580_cv_motors_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 21 eligible references (9.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ATMEGA88 | ATMEGA88 | TQFP32-08 | No supported OOMP component family could be inferred. |
| C1 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C6 | 10u | CT3528 | Component family was inferred, but package size was not. |
| C9 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| DUB2 | PRINTTASTER_SMD | SMD_SWITCH | Component family was inferred, but package size was not. |
| DUB-1 | PRINTTASTER_SMD | SMD_SWITCH | Component family was inferred, but package size was not. |
| DUB-3 | PRINTTASTER_SMD | SMD_SWITCH | Component family was inferred, but package size was not. |
| IN-1 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| IN-2 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| IN-3 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| L2 | L-EUL5038P | L5038P | No supported OOMP component family could be inferred. |
| OUT1 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| OUT2 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| OUT3 | 3,17/1,1 | 3,17_1,1 | No supported OOMP component family could be inferred. |
| U$1 | IRFR120 | DPAK | No supported OOMP component family could be inferred. |
| U$2 | IRFR120 | DPAK | No supported OOMP component family could be inferred. |
| U$3 | IRFR120 | DPAK | No supported OOMP component family could be inferred. |
| X1 | 22-23-2031 | 22-23-2031 | No supported OOMP component family could be inferred. |
| X2 | 22-23-2041 | 22-23-2041 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
