# eagle/sk720-step-sequencer/sk720-trig_out

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk720_trig_out_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk720_trig_out_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 29 eligible references (31.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_1206_1800_ohm`](https://oom.lt/electronic_resistor_1206_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R6, R7, R8, R9, R10 | 8 | [`electronic_resistor_1206_300_ohm`](https://oom.lt/electronic_resistor_1206_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ADDRESS0 | 22-23-2041 | 22-23-2041 | No supported OOMP component family could be inferred. |
| ADDRESS1 | 22-23-2041 | 22-23-2041 | No supported OOMP component family could be inferred. |
| ADDRESS2 | 22-23-2041 | 22-23-2041 | No supported OOMP component family could be inferred. |
| C1 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C3 | C-EUC0603 | C0603 | The component value could not be normalized into an OOMP ID. |
| C6 | 10u | CT3528 | Component family was inferred, but package size was not. |
| C7 | 10u | CT3528 | Component family was inferred, but package size was not. |
| IC1 | 4051D | SO16 | No supported OOMP component family could be inferred. |
| LSP1 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP2 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP3 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP4 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP5 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP6 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP7 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| LSP8 | LSP13 | LSP13 | Component family was inferred, but package size was not. |
| X1 | 22-23-2031 | 22-23-2031 | No supported OOMP component family could be inferred. |
| X2 | 22-23-2031 | 22-23-2031 | No supported OOMP component family could be inferred. |
| X3 | 22-23-2031 | 22-23-2031 | No supported OOMP component family could be inferred. |
| X4 | 22-23-2031 | 22-23-2031 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
