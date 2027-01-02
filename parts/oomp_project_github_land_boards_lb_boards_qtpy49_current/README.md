# Arduino Cards/QTPy49-01/Rev1/QTPy49

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_qtpy49_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_qtpy49_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 21 eligible references (28.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J2, J6, J7, J8 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BRD1 | QT_Py | LandBoards_BoardOutlines:QT_Py | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | Capacitor_THT:C_Rect_L7.0mm_W3.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C4 | 0.1uF | Capacitor_THT:C_Rect_L7.0mm_W3.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C5 | 0.1uF | Capacitor_THT:C_Rect_L7.0mm_W3.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C6 | 0.1uF | Capacitor_THT:C_Rect_L7.0mm_W3.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | 1N5819 | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| J1 | DCJ0202 | LandBoards_Conns:DCJ-NEW-Slotted | No supported OOMP component family could be inferred. |
| J3 | SD_Card-Connector | LandBoards_Conns:SD_CARD | No supported OOMP component family could be inferred. |
| MTG1 | 4-40_MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG2 | 4-40_MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG3 | 4-40_MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG4 | 4-40_MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| TEST | TEST COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | TEST COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U2 | AP1117 | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
