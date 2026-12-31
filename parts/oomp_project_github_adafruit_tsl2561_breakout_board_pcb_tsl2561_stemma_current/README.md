# TSL2561 Stemma

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **4 of 7 eligible references (57.1%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 19 footprints. The last render placed 3 component models. Check model coverage for U2, X1, U3, Q3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q3 | 2N7002D | SOT363 | Verify dual-channel pin grouping |
| U3 | TSL2561 | TSL2561_FN | No supported OOMP component family could be inferred. |
| X1 | STEMMA_I2C_RASMT | JSTPH4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **67 DRC violations** (52 errors and 15 warnings) and **4 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/TSL2561-breakout-board-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_stemma_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [ambient_light](../../navigation/board_pattern/sensor/optical/ambient_light/README.md) / [example_0017](../board_pattern_sensor_optical_ambient_light/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="TSL2561 STEMMA modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0642/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0360/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0383/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0504/README.md) |

[Sew tabs](#circuit-1) | [Resistor network](#circuit-2) | [I²C level shift](#circuit-3) | [Linear regulator](#circuit-4) | [Optical sensor](#circuit-5) | [Address](#circuit-6) | [I²C · JST PH](#circuit-7)

<a name="circuit-1"></a>
### Sew tabs · GND_PAD0 · SEWTAP-ALLIGATOR

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs · GND_PAD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0013](../functional_block_connector_sew_tab/example/example_0013/README.md) | GND_PAD0 SEWTAP-ALLIGATOR (unmatched) · SCL_PAD0 SEWTAP-ALLIGATOR (unmatched) · SDA_PAD0 SEWTAP-ALLIGATOR (unmatched) · VIN_PAD0 SEWTAP-ALLIGATOR (unmatched) |

<a name="circuit-2"></a>
### Resistor network · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0196](../functional_block_configuration_resistor_network/example/example_0196/README.md) | [R1 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### I²C level shift · Q3 · 2N7002D

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C level shift · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0010](../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) | [Q3 2N7002D](https://oom.lt/electronic_transistor_sot_363_dual_mosfet_n_channel_enhancement_mode_60_volt_onsemi_2n7002dw) (candidate) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0018](../functional_block_power_supply_linear_regulator_mic522533/example/example_0018/README.md)<br>↳ Input bypass · C2 10uF · VIN to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND | [U2 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Optical sensor · U3 · TSL2561

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Optical sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [tsl2561](../../navigation/functional_block/sensor/optical/tsl2561/README.md) / [example_0004](../functional_block_sensor_optical_tsl2561/example/example_0004/README.md) | U3 TSL2561 (unmatched) |

<a name="circuit-6"></a>
### Address · SJ1 · SOLDERJUMPER_2WAY

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0072](../functional_block_configuration_address/example/example_0072/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

<a name="circuit-7"></a>
### I²C · JST PH · X1 · 4 pads · 2 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²C · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a02a5f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [example_0008](../functional_block_connector_i2c/example/example_0008/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [ph](../../navigation/functional_block/connector/i2c/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/i2c/jst/ph/2_mm/README.md) | X1 STEMMA_I2C_RASMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
