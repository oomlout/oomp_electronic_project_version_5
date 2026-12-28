# Hardware/MAX30105_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 19 eligible references (73.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 27 footprints. The last render placed 10 component models. Check model coverage for U1, U2, Q2, TP1, Q1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R5, R8, R9 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| TP1 | 1.8V Test | PAD.03X.04 | No supported OOMP component family could be inferred. |
| U1 | 1.8V/100mA | SC70 | No supported OOMP component family could be inferred. |
| U2 | MAX30105 | OLGA-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MAX30105_Particle_Sensor_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [example_0155](../board_pattern_sensor_breakout_i2c/example/example_0155/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="MAX30105 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0499/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0231/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0285/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0297/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0385/README.md) |

[Pullups · I²C](#circuit-1) | [Bus channel](#circuit-2) | [Linear regulator](#circuit-3) | [Optical sensor](#circuit-4) | [Resistor](#circuit-5) | [Strap](#circuit-6) | [I²C header](#circuit-7) | [Test contacts](#circuit-8)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0221](../functional_block_communication_i2c_pullups/example/example_0221/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP3 PU (unmatched) |

<a name="circuit-2"></a>
### Bus channel · 2 × 200mA/50V

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0093](../functional_block_level_translation_mosfet_bus_channel/example/example_0093/README.md) | Q1 200mA/50V (unmatched) · [R9 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0094](../functional_block_level_translation_mosfet_bus_channel/example/example_0094/README.md) | Q2 200mA/50V (unmatched) · [R8 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U1 · 1.8V/100mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sp6214](../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_sp6214/example/example_0006/README.md)<br>↳ Input bypass · C1 0.1uF · 5V to GND<br>↳ Input bypass · C5 10uF/10V · 5V to GND<br>↳ Output bypass · C3 0.1uF · 1.8V to GND<br>↳ Output bypass · C4 4.7uF · 1.8V to GND | U1 1.8V/100mA (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 10uF/10V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-4"></a>
### Optical sensor · U2 · MAX30105

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [max30105](../../navigation/functional_block/sensor/optical/max30105/README.md) / [example_0001](../functional_block_sensor_optical_max30105/example/example_0001/README.md) | U2 MAX30105 (unmatched) |

<a name="circuit-5"></a>
### Resistor · R5 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0872](../functional_block_analog_resistor/example/example_0872/README.md) | [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-6"></a>
### Strap · JP2 · INT

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0761](../functional_block_configuration_strap/example/example_0761/README.md) | JP2 INT (unmatched) |

<a name="circuit-7"></a>
### I²C header · J2 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2157](../functional_block_connector_header/example/example_2157/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-8"></a>
### Test contacts · TP1 · 1.8V Test

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0781](../functional_block_test_contact/example/example_0781/README.md) | TP1 1.8V Test (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 54 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
