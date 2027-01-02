# bed-occupancy/pcb/bed-occupancy

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_thorio_esphome_projects_bed_occupancy_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_thorio_esphome_projects_bed_occupancy_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 16 eligible references (37.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4, H5 | 5 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711`](https://oom.lt/electronic_ic_converter_load_cell_amplifier_sop_16_avia_semiconductor_hx711) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1μF | Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm | Component family was inferred, but package size was not. |
| J1 | PWR | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J3 | CELL_FL | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J4 | CELL_FR | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J5 | CELL_RL | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J6 | CELL_RR | Connector_JST:JST_XH_B3B-XH-A_1x03_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J7 | BTN1 | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J8 | BTN2 | Connector_JST:JST_XH_B2B-XH-A_1x02_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| U2 | ESP-01S | !Custom:ESP-01 | No supported OOMP component family could be inferred. |
| U3 | mini-360 | !Custom:mini-360 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/thorio/esphome-projects)
