# Hardware/SparkFun_Differential_I2C_Breakout_PCA9615_Qwiic

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 23 eligible references (95.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 35 footprints. The last render placed 14 component models. Check model coverage for J1, J3, J2, J5, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placement_review |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R6 | 4 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_interface_differential_i2c_buffer_tssop_10_nxp_pca9615dpz`](https://oom.lt/electronic_ic_interface_differential_i2c_buffer_tssop_10_nxp_pca9615dpz) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J3 | RJ45 | RJ45-8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Differential_I2C_Breakout_PCA9615_Qwiic)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [differential_i2c](../../navigation/board_pattern/interface/differential_i2c/README.md) / [example_0001](../board_pattern_interface_differential_i2c/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Differential I2 C Breakout PCA9615 Qwiic modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0040/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0027/README.md) |

[Buffer · I²C](#circuit-1) | [Termination · I²C](#circuit-2) | [Qwiic · I²C](#circuit-3) | [Pullups · I²C](#circuit-4) | [Supply select](#circuit-5) | [Data only header](#circuit-6) | [Power header](#circuit-7) | [Modular](#circuit-8) | [Rail isolation](#circuit-9)

<a name="circuit-1"></a>
### Buffer · I²C · U1 · PCA9615

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buffer · I²C · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [buffer](../../navigation/functional_block/communication/i2c/buffer/README.md) / [pca9615](../../navigation/functional_block/communication/i2c/buffer/pca9615/README.md) / [example_0001](../functional_block_communication_i2c_buffer_pca9615/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VDD_A to GND<br>↳ Local bypass · C3 1.0uF · VDD_A to GND | [U1 PCA9615](https://oom.lt/electronic_ic_interface_differential_i2c_buffer_tssop_10_nxp_pca9615dpz) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Termination · I²C · 2 × 100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Termination · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [termination](../../navigation/functional_block/communication/i2c/termination/README.md) / [example_0001](../functional_block_communication_i2c_termination/example/example_0001/README.md) | [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R1 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R3 390](https://oom.lt/electronic_resistor_0603_390_ohm) |
| [B3 · Termination · I²C · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [termination](../../navigation/functional_block/communication/i2c/termination/README.md) / [example_0002](../functional_block_communication_i2c_termination/example/example_0002/README.md) | [R5 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R4 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R6 390](https://oom.lt/electronic_resistor_0603_390_ohm) |

<a name="circuit-3"></a>
### Qwiic · I²C · J1 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Qwiic · I²C · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0012](../functional_block_connector_i2c_qwiic/example/example_0012/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J6 I2C_STANDARD_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R7 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0108](../functional_block_communication_i2c_pullups/example/example_0108/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP2 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Supply select · JP1 · JUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Supply select · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0010](../functional_block_configuration_supply_select/example/example_0010/README.md) | JP1 JUMPER (unmatched) |

<a name="circuit-6"></a>
### Data only header · J5 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1364](../functional_block_connector_header/example/example_1364/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Power header · J4 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1365](../functional_block_connector_header/example/example_1365/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Modular · J3 · RJ45

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Modular · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0011](../functional_block_connector_modular/example/example_0011/README.md) | J3 RJ45 (unmatched) |

<a name="circuit-9"></a>
### Rail isolation · 2 × JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail isolation · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [example_0005](../functional_block_power_supply_rail_isolation/example/example_0005/README.md) | JP3 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B11 · Rail isolation · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [example_0006](../functional_block_power_supply_rail_isolation/example/example_0006/README.md) | JP4 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

DSCL and DSDA run to RJ45 pairs 1/2 and 7/8. JP1 links rails. JP3 and JP4 can feed RJ45 pins 4 and 5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 66 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B4) | Local I²C | SCL and SDA reach U1 and both Qwiic sockets. JP2 controls the 4.7k pull-ups to VDD_A. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B7) | Bus enable | EN reaches the PCA9615 enable pin. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B8) | Cable rail | VDD_B and GND serve the differential side. Check JP1, JP3 and JP4 before feeding power. |
<!-- catalogue-blocks:end -->
