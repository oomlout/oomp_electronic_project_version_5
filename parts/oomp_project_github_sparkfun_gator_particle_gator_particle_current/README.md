# Hardware/GatorParticle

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

OOMP matched **13 of 20 eligible references (65.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| Q1 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | 1.8V/100mA | SC70 | No supported OOMP component family could be inferred. |
| U2 | 30102 | OLGA-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_particle)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_particle_gator_particle_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [particulate_matter](../../navigation/board_pattern/sensor/environmental/particulate_matter/README.md) / [example_0004](../board_pattern_sensor_environmental_particulate_matter/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Gator Particle modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1026/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0476/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0831/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0928/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0584/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0637/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0826/README.md) |

[Load switch](#circuit-1) | [Indicator](#circuit-2) | [Bus channel](#circuit-3) | [Linear regulator](#circuit-4) | [Optical sensor](#circuit-5) | [Diode](#circuit-6) | [Rail bias](#circuit-7) | [Contact](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### Load switch · Q3 · 2.5A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load switch · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [example_0030](../functional_block_power_supply_load_switch/example/example_0030/README.md) | [Q3 2.5A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · D3 3.6V (unmatched) |

<a name="circuit-2"></a>
### Indicator · D4 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0373](../functional_block_indicator_status_power/example/example_0373/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Bus channel · 2 × 220mA/50V/3.5Ω

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0107](../functional_block_level_translation_mosfet_bus_channel/example/example_0107/README.md) | Q1 220mA/50V/3.5Ω (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B4 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0108](../functional_block_level_translation_mosfet_bus_channel/example/example_0108/README.md) | Q2 220mA/50V/3.5Ω (unmatched) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U1 · 1.8V/100mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sp6214](../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) / [example_0011](../functional_block_power_supply_linear_regulator_sp6214/example/example_0011/README.md)<br>↳ Input bypass · C1 0.1uF · 3.3V to GND<br>↳ Input bypass · C5 10uF · 3.3V to GND<br>↳ Output bypass · C3 0.1uF · 1.8V to GND<br>↳ Output bypass · C4 4.7uF · 1.8V to GND | U1 1.8V/100mA (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-5"></a>
### Optical sensor · U2 · 30102

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [max30102](../../navigation/functional_block/sensor/optical/max30102/README.md) / [example_0001](../functional_block_sensor_optical_max30102/example/example_0001/README.md) | U2 30102 (unmatched) |

<a name="circuit-6"></a>
### Diode · 2 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0541](../functional_block_analog_diode/example/example_0541/README.md) | D1 3.6V (unmatched) |
| [B8 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0540](../functional_block_analog_diode/example/example_0540/README.md) | D2 3.6V (unmatched) |

<a name="circuit-7"></a>
### Rail bias · R5 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2228](../functional_block_analog_rail_bias/example/example_2228/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-8"></a>
### Contact · 8 × GATORGATOR_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J1 GATORGATOR_MINI (unmatched) |
| [B11 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0456](../functional_block_connector_contact/example/example_0456/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B12 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B13 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B14 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B15 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0456](../functional_block_connector_contact/example/example_0456/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B16 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B17 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J8 GATORGATOR_MINI (unmatched) |

<a name="circuit-9"></a>
### Test contacts · TP1 · 1.8V Test

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fef171&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0781](../functional_block_test_contact/example/example_0781/README.md) | TP1 1.8V Test (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The MAX30102 uses 1.8V and 3.3V. Q1/2 translate SDA and SCL. Q3 separates the supply contacts from 3.3V. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
