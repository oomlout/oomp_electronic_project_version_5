# ErgoSNM_Keyboard/rev2/thumb_cluster/thumb_cluster

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_siderakb_ergo_snm_keyboard_thumb_cluster_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_siderakb_ergo_snm_keyboard_thumb_cluster_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 19 eligible references (26.3%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4, H5 | 5 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D3 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D4 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D5 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D6 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| EC1 | RotaryEncoder_Switch | Rotary_Encoder:RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm | No supported OOMP component family could be inferred. |
| J1 | Conn_01x08 | ErgoSNM_Keyboard:FPC_8P_0.5mm_AFC01-S08FCA-00 | Component family was inferred, but package size was not. |
| KEY1 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |
| KEY2 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |
| KEY3 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |
| KEY4 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |
| KEY5 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |
| KEY6 | SW_Push_45deg | key-switches:MX_switch_PTH_hotswap_A | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/siderakb/ergo-snm-keyboard)
