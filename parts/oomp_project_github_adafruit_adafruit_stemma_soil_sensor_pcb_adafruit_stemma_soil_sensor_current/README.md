# Adafruit STEMMA Soil Sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 10 eligible references (70.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 23 footprints. The last render placed 5 component models. Check model coverage for U2, Q3, D1, IC1, X1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ATSAMD10D14A | QFN24_4MM | No supported OOMP component family could be inferred. |
| Q3 | 2N7002D | SOT363 | Verify dual-channel pin grouping |
| X1 | STEMMA_I2C_RASMT | JSTPH4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **50 DRC violations** (23 errors and 27 warnings) and **0 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-STEMMA-Soil-Sensor-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stemma_soil_sensor_pcb_adafruit_stemma_soil_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [moisture](../../navigation/board_pattern/sensor/moisture/README.md) / [soil](../../navigation/board_pattern/sensor/moisture/soil/README.md) / [example_0006](../board_pattern_sensor_moisture_soil/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit STEMMA Soil Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0920/README.md) · [USB data](../interface_digital_usb/example/example_0328/README.md) · [SWD](../interface_programming_swd/example/example_0142/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0141/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0750/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0831/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0527/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0567/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0740/README.md) |

[Resistor network](#circuit-1) | [Activity](#circuit-2) | [I²C level shift](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Address](#circuit-6) | [I²C · JST PH](#circuit-7) | [Debug bias](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### Resistor network · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0196](../functional_block_configuration_resistor_network/example/example_0196/README.md) | [R6 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-2"></a>
### Activity · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0315](../functional_block_indicator_activity/example/example_0315/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### I²C level shift · Q3 · 2N7002D

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C level shift · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0010](../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) | [Q3 2N7002D](https://oom.lt/electronic_transistor_sot_363_dual_mosfet_n_channel_enhancement_mode_60_volt_onsemi_2n7002dw) (candidate) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · ATSAMD10D14A

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd10d14a](../../navigation/functional_block/controller/microcontroller/atsamd10d14a/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd10d14a/example/example_0001/README.md) | IC1 ATSAMD10D14A (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U2 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0018](../functional_block_power_supply_linear_regulator_mic522533/example/example_0018/README.md)<br>↳ Input bypass · C5 10uF · VIN to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND | [U2 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Address · 2 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0123](../functional_block_configuration_address/example/example_0123/README.md) | SJ8 SOLDERJUMPER (unmatched) |
| [B7 · Address · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0124](../functional_block_configuration_address/example/example_0124/README.md) | SJ9 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### I²C · JST PH · X1 · 4 pads · 2 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C · JST PH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [example_0011](../functional_block_connector_i2c/example/example_0011/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [ph](../../navigation/functional_block/connector/i2c/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/i2c/jst/ph/2_mm/README.md) | X1 STEMMA_I2C_RASMT (unmatched) |

<a name="circuit-8"></a>
### Debug bias · R1 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Debug bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_bias](../../navigation/functional_block/programming/debug_bias/README.md) / [example_0005](../functional_block_programming_debug_bias/example/example_0005/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-9"></a>
### Test contacts · 3 × TPTP15R · TPTP10R

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0402](../functional_block_test_contact/example/example_0402/README.md) | TP3 TPTP10R (unmatched) |
| [B11 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0259](../functional_block_test_contact/example/example_0259/README.md) | TP1 TPTP15R (unmatched) |
| [B12 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0403](../functional_block_test_contact/example/example_0403/README.md) | TP2 TPTP15R (unmatched) |
| [B13 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e56f1b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0404](../functional_block_test_contact/example/example_0404/README.md) | TP4 TPTP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1 clock and data reach the 3.3V side through Q3. R6 biases both domains. TP1, TP2 and TP4 expose SWCLK, SWDIO and reset. TP3 reaches SENSOR.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
