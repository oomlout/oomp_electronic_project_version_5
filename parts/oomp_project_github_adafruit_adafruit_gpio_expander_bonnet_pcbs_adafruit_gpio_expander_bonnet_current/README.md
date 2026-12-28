# Adafruit GPIO Expander Bonnet Rev C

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

OOMP matched **21 of 25 eligible references (84.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 114 other references. The PCB contains 100 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3, JP5, JP6, JP8, JP9 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PIN1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_21_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_21_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | MCP23017SS | SSOP28 | No supported OOMP component family could be inferred. |
| JP2 | IDC2x8 | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| JP7 | IDC2x8 | 2X08_SHROUDED | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | PI_BONNET_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-GPIO-Expander-Bonnet-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gpio_expander_bonnet_pcbs_adafruit_gpio_expander_bonnet_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface_shield](../../navigation/board_pattern/interface_shield/README.md) / [i2c](../../navigation/board_pattern/interface_shield/i2c/README.md) / [example_0004](../board_pattern_interface_shield_i2c/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit GPIO Expander Bonnet modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0665/README.md) · [SPI](../interface_digital_spi/example/example_0285/README.md) · [UART](../interface_digital_uart/example/example_0345/README.md) |
| [Form factor](../form_factor/README.md) | [Raspberry Pi Bonnet](../form_factor_raspberry_pi_bonnet/example/example_0016/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0166/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0095/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0310/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0372/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0396/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0523/README.md) |

[I²C · JST SH](#circuit-1) | [Bus channel](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Io expander](#circuit-7) | [Address](#circuit-8) | [Strap](#circuit-9) | [GPIO header](#circuit-10) | [Return only header](#circuit-11) | [Power header](#circuit-12) | [Data only header](#circuit-13) | [GPIO header](#circuit-14) | [GPIO header](#circuit-15)

<a name="circuit-1"></a>
### I²C · JST SH · CONN1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0132](../functional_block_connector_i2c_stemma_qt/example/example_0132/README.md)<br>CONN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [CONN1 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP9 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-2"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0043](../functional_block_level_translation_mosfet_bus_channel/example/example_0043/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0044](../functional_block_level_translation_mosfet_bus_channel/example/example_0044/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U1 · RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_rt9080/example/example_0006/README.md)<br>↳ Input bypass · C3 10uF · 5.0V to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND | [U1 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C2 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0364](../functional_block_analog_capacitor/example/example_0364/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · 3 × 10K · 2 × DNP

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0463](../functional_block_analog_rail_bias/example/example_0463/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0134](../functional_block_analog_rail_bias/example/example_0134/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0133](../functional_block_analog_rail_bias/example/example_0133/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0465](../functional_block_analog_rail_bias/example/example_0465/README.md) | R8 DNP (unmatched) |
| [B10 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0464](../functional_block_analog_rail_bias/example/example_0464/README.md) | R9 DNP (unmatched) |

<a name="circuit-6"></a>
### Resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0236](../functional_block_analog_resistor/example/example_0236/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0237](../functional_block_analog_resistor/example/example_0237/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Io expander · IC1 · MCP23017SS

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Io expander · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [mcp23017](../../navigation/functional_block/communication/io_expander/mcp23017/README.md) / [example_0003](../functional_block_communication_io_expander_mcp23017/example/example_0003/README.md) | IC1 MCP23017SS (unmatched) |

<a name="circuit-8"></a>
### Address · 2 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Address · ADDR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0105](../functional_block_configuration_address/example/example_0105/README.md) | ADDR0 SOLDERJUMPER (unmatched) |
| [B15 · Address · ADDR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0106](../functional_block_configuration_address/example/example_0106/README.md) | ADDR1 SOLDERJUMPER (unmatched) |

<a name="circuit-9"></a>
### Strap · SOLDERJUMPER · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · ADDR2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0255](../functional_block_configuration_strap/example/example_0255/README.md) | ADDR2 SOLDERJUMPER (unmatched) |
| [B17 · Strap · VIO_SELECT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0256](../functional_block_configuration_strap/example/example_0256/README.md) | VIO_SELECT0 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-10"></a>
### GPIO header · 21 pads · 2.54 mm · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · GPIO header · PIN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0805](../functional_block_connector_header/example/example_0805/README.md)<br>PIN1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [PIN1 HEADER-1X21](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_21_pin) |
| [B21 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0959](../functional_block_connector_header/example/example_0959/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### Return only header · JP1 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Return only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0336](../functional_block_connector_header/example/example_0336/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0806](../functional_block_connector_header/example/example_0806/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B22 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0335](../functional_block_connector_header/example/example_0335/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-13"></a>
### Data only header · JP8 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0807](../functional_block_connector_header/example/example_0807/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP8 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-14"></a>
### GPIO header · 2 × 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0808](../functional_block_connector_header/example/example_0808/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP2 IDC2x8 (unmatched) |
| [B25 · GPIO header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0809](../functional_block_connector_header/example/example_0809/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP7 IDC2x8 (unmatched) |

<a name="circuit-15"></a>
### GPIO header · RPI1 · 82 pads

| Circuit and taxonomy | Components |
|---|---|
| [B26 · GPIO header · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60268&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0015](../functional_block_connector_host_raspberry_pi/example/example_0015/README.md)<br>RPI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | RPI1 RASPBERRYPI_BPLUS_BONNET_THMSMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original JP7.1 connects GPB0 at IC1.1. The export joins GPA0. VIO_SELECT0 chooses VCCIO for the expanded side. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 221 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP9](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access | SCL_3V and SDA_3V reach the low side of Q1/2. |
| [PIN1](oomp_normalized/presentation/functional_blocks.html#B18) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | Ground access | Shared contacts on GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B20) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | Digital I/O | GPIO20 and GPIO21 reach the Pi. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | Power rails | Shared contacts on 5.0V. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B23) | Control contacts | INTA and INTB reach IC1 with separate pull-ups. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Digital I/O | GPA0 through GPA7 reach IC1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B25) | Digital I/O | GPB0 through GPB7 reach IC1. Pin 1 follows original GPB0. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B26) | Pi expander bus | SCL_3V and SDA_3V serve the expander. The 3.3VPI label has no other endpoint. |
<!-- catalogue-blocks:end -->
