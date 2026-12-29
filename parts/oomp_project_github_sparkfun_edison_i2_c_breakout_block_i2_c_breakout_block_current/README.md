# Hardware/I2C_Breakout_Block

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

OOMP matched **9 of 12 eligible references (75.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur`](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$3 | 1 | [`electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51`](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | M04SMD_RA_FEMALE | 1X04_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_I2C_Breakout_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_i2_c_breakout_block_i2_c_breakout_block_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c](../../navigation/board_pattern/interface/i2c/README.md) / [example_0004](../board_pattern_interface_i2c/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="I2 C Breakout Block modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0157/README.md) · [UART](../interface_digital_uart/example/example_0076/README.md) · [USB data](../interface_digital_usb/example/example_0054/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0065/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0086/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0089/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0115/README.md) |

[Linear regulator](#circuit-1) | [Pca9306](#circuit-2) | [Strap](#circuit-3) | [I²C header](#circuit-4) | [GPIO header](#circuit-5) | [Edison](#circuit-6)

<a name="circuit-1"></a>
### Linear regulator · U1 · MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_mic5205/example/example_0001/README.md)<br>↳ Input bypass · C3 10uF · VSYS to GND<br>↳ Output bypass · C4 10uF · 3.3V-REGULATED to GND | U1 MIC5205 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-2"></a>
### Pca9306 · U2 · PCA9306

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pca9306 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [pca9306](../../navigation/functional_block/level_translation/integrated/pca9306/README.md) / [example_0003](../functional_block_level_translation_integrated_pca9306/example/example_0003/README.md) | [U2 PCA9306](https://oom.lt/electronic_ic_interface_bidirectional_i2c_level_translator_vssop_8_texas_instruments_pca9306dcur) · [R3 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · R4 DNP (unmatched) · R5 DNP (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Strap · SJ1 · Power Select

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0540](../functional_block_configuration_strap/example/example_0540/README.md) | SJ1 Power Select (unmatched) |

<a name="circuit-4"></a>
### I²C header · JP2 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1564](../functional_block_connector_header/example/example_1564/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 M04SMD_RA_FEMALE (unmatched) |

<a name="circuit-5"></a>
### GPIO header · U$3 · 2 × 37 · 0.4 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · GPIO header · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [example_0001](../functional_block_connector_header_edison/example/example_0001/README.md)<br>U$3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [0_4_mm](../../navigation/functional_block/connector/gpio/header/0_4_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/0_4_mm/dual_row/README.md) | [U$3 EDISON_CONNECTOR_FULLHEADER](https://oom.lt/electronic_connector_df40_0_4_mm_pitch_surface_mount_70_pin_plug_hirose_df40c_70dp_0_4v_51) |

<a name="circuit-6"></a>
### Edison · U$2 · EDISON_CONNECTOR_FULLMOUNTING_HOLES

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Edison · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=239f55&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [example_0002](../functional_block_connector_host_edison/example/example_0002/README.md) | U$2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

GP19/20 feed U2 from the Edison sheet. SJ1 selects the VOUT pull-up domain between the MIC5205 rail and VSYS. R4/R5 marked DNP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 170 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Translated I2C | HV_SCL/SDA reach PCA9306 with pull-ups to SJ1-selected VOUT. Includes ground. |
| [U$3](oomp_normalized/presentation/functional_blocks.html#B5) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. GP19/20 branch to U2. |
<!-- catalogue-blocks:end -->
