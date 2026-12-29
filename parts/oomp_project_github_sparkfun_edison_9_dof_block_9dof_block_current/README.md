# Hardware/9dof_block

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **14 of 16 eligible references (87.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U4 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | LSM9DS0 | LGA-24 | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_9DOF_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [imu](../../navigation/board_pattern/sensor/motion/imu/README.md) / [nine_axis](../../navigation/board_pattern/sensor/motion/imu/nine_axis/README.md) / [example_0013](../board_pattern_sensor_motion_imu_nine_axis/example/example_0013/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="9dof block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0591/README.md) · [UART](../interface_digital_uart/example/example_0312/README.md) · [USB data](../interface_digital_usb/example/example_0210/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0079/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0327/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0528/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0350/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0454/README.md) |

[Linear regulator](#circuit-1) | [Motion sensor](#circuit-2) | [Mode](#circuit-3) | [Address](#circuit-4) | [Strap](#circuit-5) | [GPIO header](#circuit-6) | [Edison](#circuit-7)

<a name="circuit-1"></a>
### Linear regulator · U4 · MIC52053.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0015](../functional_block_power_supply_linear_regulator_mic5205/example/example_0015/README.md)<br>↳ Input bypass · C1 1.0uF · VSYS to GND<br>↳ Output bypass · C2 10uF · 3.3V_LOCAL to GND | [U4 MIC52053.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Motion sensor · U1 · LSM9DS0

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm9ds0](../../navigation/functional_block/sensor/motion/lsm9ds0/README.md) / [example_0002](../functional_block_sensor_motion_lsm9ds0/example/example_0002/README.md)<br>↳ Local bypass · C3 1.0uF · 3.3V_LOCAL to GND<br>↳ Local bypass · C4 0.1uF · 3.3V_LOCAL to GND | U1 LSM9DS0 (unmatched) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) · [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-3"></a>
### Mode · JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL · JUMPER-PAD-3-NC_BY_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0055](../functional_block_configuration_mode/example/example_0055/README.md) | SJ8 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) · SJ9 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 JUMPER-PAD-3-NOYES_SILK (unmatched) |
| [B4 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0056](../functional_block_configuration_mode/example/example_0056/README.md) | SJ2 JUMPER-PAD-3-NC_BY_TRACE (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ4 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ5 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-4"></a>
### Address · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0212](../functional_block_configuration_address/example/example_0212/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_PASTE (unmatched) · SJ7 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ16 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B6 · Address · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0213](../functional_block_configuration_address/example/example_0213/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ15 JUMPER-PAD-2-NC_BY_PASTE (unmatched) · SJ6 JUMPER-PAD-2-NOYES_SILK (unmatched) · SJ17 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-5"></a>
### Strap · 5 × JUMPER-PAD-2-NOYES_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0816](../functional_block_configuration_strap/example/example_0816/README.md) | SJ10 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B8 · Strap · SJ11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0819](../functional_block_configuration_strap/example/example_0819/README.md) | SJ11 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B9 · Strap · SJ12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0820](../functional_block_configuration_strap/example/example_0820/README.md) | SJ12 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B10 · Strap · SJ13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0817](../functional_block_configuration_strap/example/example_0817/README.md) | SJ13 JUMPER-PAD-2-NOYES_SILK (unmatched) |
| [B11 · Strap · SJ14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0818](../functional_block_configuration_strap/example/example_0818/README.md) | SJ14 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-6"></a>
### GPIO header · U3 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U3 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-7"></a>
### Edison · U2 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Edison · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

LSM9DS0 runs from 3.3V_LOCAL with 1.8V I/O. SJ8/9 select SPI2 or I2C1. Check separate CS, SDO and interrupt straps. Assembly state unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 222 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B12) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. SJ8/9 select SPI2 or I2C1 for U1. |
<!-- catalogue-blocks:end -->
