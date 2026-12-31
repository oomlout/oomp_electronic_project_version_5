# Hardware/Connector/KiCad/SparkFun RTK Facet - External Connector

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 13 eligible references (69.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 38 footprints. The last render placed 5 component models. Check model coverage for J5, J3, F1, J2, J9, J4, J1, F3.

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


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_external_connector_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rtk_adapter](../../navigation/board_pattern/interface/rtk_adapter/README.md) / [example_0001](../board_pattern_interface_rtk_adapter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun RTK Facet External Connector modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0108/README.md) · [UART](../interface_digital_uart/example/example_0052/README.md) · [USB data](../interface_digital_usb/example/example_0041/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0028/README.md) |
| [Component role](../component_role/README.md) | [USB data-line protection device](../component_role_connector_usb_data_line_protection/example/example_0003/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0033/README.md) |

[I²C · JST](#circuit-1) | [Rail bias](#circuit-2) | [Strap](#circuit-3) | [Flex](#circuit-4) | [UART header](#circuit-5) | [Power and data · JST](#circuit-6) | [Data only · JST](#circuit-7) | [USB](#circuit-8) | [Overcurrent](#circuit-9) | [Transient suppression](#circuit-10)

<a name="circuit-1"></a>
### I²C · JST · J4 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0028](../functional_block_connector_i2c_qwiic/example/example_0028/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J4 Qwiic](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) |

<a name="circuit-2"></a>
### Rail bias · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0944](../functional_block_analog_rail_bias/example/example_0944/README.md) | [R16 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B3 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0945](../functional_block_analog_rail_bias/example/example_0945/README.md) | [R17 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-3"></a>
### Strap · JP0 · Measure

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · JP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0511](../functional_block_configuration_strap/example/example_0511/README.md) | JP0 Measure (unmatched) |

<a name="circuit-4"></a>
### Flex · 2 × Conn_01x12_FPC_0.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Flex · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0014](../functional_block_connector_flex/example/example_0014/README.md) | J1 Conn_01x12_FPC_0.5mm (unmatched) |
| [B6 · Flex · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0015](../functional_block_connector_flex/example/example_0015/README.md) | J3 Conn_01x12_FPC_0.5mm (unmatched) |

<a name="circuit-5"></a>
### UART header · 2 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · UART header · J11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1491](../functional_block_connector_header/example/example_1491/README.md)<br>J11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J11 Conn_01x04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · UART header · J12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1492](../functional_block_connector_header/example/example_1492/README.md)<br>J12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J12 Conn_01x04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Power and data · JST · J2 · 4 pads · 1.25 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0009](../functional_block_connector_uart/example/example_0009/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [1_25_mm](../../navigation/functional_block/connector/power_and_data/jst/1_25_mm/README.md) | J2 JST_Locking_4 (unmatched) |

<a name="circuit-7"></a>
### Data only · JST · J9 · 4 pads · 1.25 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only · JST · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0010](../functional_block_connector_uart/example/example_0010/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [1_25_mm](../../navigation/functional_block/connector/data/jst/1_25_mm/README.md) | J9 JST_Locking_4 (unmatched) |

<a name="circuit-8"></a>
### USB · J5 · USB_C_Receptacle

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0201](../functional_block_connector_usb/example/example_0201/README.md) | [J5 USB_C_Receptacle](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) |

<a name="circuit-9"></a>
### Overcurrent · 6V/0.5A/1A · 6V/2.0A/4.0A

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0017](../functional_block_protection_overcurrent/example/example_0017/README.md) | [F1 6V/0.5A/1A](https://oom.lt/electronic_fuse_0805_resettable) |
| [B13 · Overcurrent · F3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0018](../functional_block_protection_overcurrent/example/example_0018/README.md) | [F3 6V/2.0A/4.0A](https://oom.lt/electronic_fuse_1210_resettable) |

<a name="circuit-10"></a>
### Transient suppression · D1 · DT1042-04SO

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Transient suppression · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=173bc5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0029](../functional_block_protection_transient_suppression/example/example_0029/README.md) | [D1 DT1042-04SO](https://oom.lt/electronic_diode_tvs_array_sot_26_diodes_incorporated_dt1042_04so) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J12 carry external serial. J9 and J11 carry ZED serial with battery feed via F1. J5 and J3 share USB data directly with D1 shunts.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 80 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
