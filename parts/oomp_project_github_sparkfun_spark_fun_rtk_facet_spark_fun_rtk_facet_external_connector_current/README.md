# Hardware/Connector/KiCad/SparkFun RTK Facet - External Connector

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **9 of 13 eligible references (69.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 38 footprints. The last render placed 5 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so`](https://oom.lt/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| F3 | 1 | [`electronic_fuse_1210_resettable`](https://oom.lt/electronic_fuse_1210_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | placement_review |
| J5 | 1 | [`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | missing_model |
| J11, J12 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R16, R17 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x12_FPC_0.5mm | SparkFun-Connector:FPC_0.5mm-12 | Component family was inferred, but package size was not. |
| J2 | JST_Locking_4 | SparkFun-Connector:JST_SMD_1.25mm-4_Locking | Component family was inferred, but package size was not. |
| J3 | Conn_01x12_FPC_0.5mm | SparkFun-Connector:FPC_0.5mm-12 | Component family was inferred, but package size was not. |
| J9 | JST_Locking_4 | SparkFun-Connector:JST_SMD_1.25mm-4_Locking | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_RTK_Facet)


<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J12 carry external serial. J9 and J11 carry ZED serial with battery feed via F1. J5 and J3 share USB data directly with D1 shunts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 80 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
