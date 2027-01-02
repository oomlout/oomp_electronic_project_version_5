# RetroCPUs/JoyPad/Rev2/JoyPad

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_joy_pad_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_joy_pad_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **9 of 24 eligible references (37.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | M09H | Connector_Dsub:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset4.94mm_Housed_MountingHolesOffset7.48mm | No supported OOMP component family could be inferred. |
| MTG1 | MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG2 | MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG3 | MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG4 | MTG_HOLE | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW3 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW4 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW5 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW6 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW7 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW8 | SW_Push | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| TEST | CONN_1 | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | CONN_1 | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
