# kicad/kicad

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_eva_eko_knife_whetting_level_kicad_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_eva_eko_knife_whetting_level_kicad_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **1 of 9 eligible references (11.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| REF** | 1 | [`mechanical_mounting_hole_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT+1 | Conn_01x01 | Connector_Wire:SolderWire-0.1sqmm_1x01_D0.4mm_OD1mm | No supported OOMP component family could be inferred. |
| BAT-1 | Conn_01x01 | Connector_Wire:SolderWire-0.1sqmm_1x01_D0.4mm_OD1mm | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | Button_Switch_SMD:SW_Push_1P1T_NO_CK_KSC6xxG | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | Button_Switch_SMD:SW_Push_1P1T_NO_CK_KSC6xxG | No supported OOMP component family could be inferred. |
| SW_POWER1 | SW_SPDT | Button_Switch_SMD:SW_SPDT_Shouhan_MSK12C02 | No supported OOMP component family could be inferred. |
| U1 | nice_nano | nice_nano:nice_nano_with_bat_pins | No supported OOMP component family could be inferred. |
| U2 | GY-BNO08X | Connector_PinHeader_2.54mm:PinHeader_1x10_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| U3 | SSD1306_OLED_042 | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/evaEko/knife_whetting_level)
