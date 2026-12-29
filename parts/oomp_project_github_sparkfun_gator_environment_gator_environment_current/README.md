# Hardware/Gator_Environment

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R6 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R13, R14 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280`](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| D3 | 3.6V | SOD-323 | Component family was inferred, but package size was not. |
| U2 | CCS811 | LGA10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/gator_environment)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gator_environment_gator_environment_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0011](../board_pattern_sensor_environmental_multi_parameter/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Gator Environment modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0712/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0334/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0578/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0645/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0651/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0256/README.md) |

[Indicator](#circuit-1) | [Pullups · I²C](#circuit-2) | [Environmental sensor](#circuit-3) | [Environmental sensor](#circuit-4) | [Diode](#circuit-5) | [Address bias](#circuit-6) | [Rail bias](#circuit-7) | [Transistor](#circuit-8) | [Contact](#circuit-9)

<a name="circuit-1"></a>
### Indicator · D4 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0300](../functional_block_indicator_status_power/example/example_0300/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Pullups · I²C · R13 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0299](../functional_block_communication_i2c_pullups/example/example_0299/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Environmental sensor · U3 · BME280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Environmental sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [example_0016](../functional_block_sensor_environmental_bme280/example/example_0016/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND | [U3 BME280](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Environmental sensor · U2 · CCS811

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Environmental sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ccs811](../../navigation/functional_block/sensor/environmental/ccs811/README.md) / [example_0007](../functional_block_sensor_environmental_ccs811/example/example_0007/README.md)<br>↳ Local bypass · C2 1.0uF · 3.3V to GND | U2 CCS811 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Diode · 3 × 3.6V

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0541](../functional_block_analog_diode/example/example_0541/README.md) | D1 3.6V (unmatched) |
| [B6 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0540](../functional_block_analog_diode/example/example_0540/README.md) | D2 3.6V (unmatched) |
| [B7 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0511](../functional_block_analog_diode/example/example_0511/README.md) | D3 3.6V (unmatched) |

<a name="circuit-6"></a>
### Address bias · 2 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0078](../functional_block_configuration_address_bias/example/example_0078/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B10 · Address bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0043](../functional_block_configuration_address_bias/example/example_0043/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-7"></a>
### Rail bias · 100k · 10k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0930](../functional_block_analog_rail_bias/example/example_0930/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1832](../functional_block_analog_rail_bias/example/example_1832/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0932](../functional_block_analog_rail_bias/example/example_0932/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-8"></a>
### Transistor · Q1 · 2.5A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0305](../functional_block_analog_transistor/example/example_0305/README.md) | [Q1 2.5A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) |

<a name="circuit-9"></a>
### Contact · 8 × GATORGATOR_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J1 GATORGATOR_MINI (unmatched) |
| [B15 · Contact · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J2 GATORGATOR_MINI (unmatched) |
| [B16 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0397](../functional_block_connector_contact/example/example_0397/README.md) | J3 GATORGATOR_MINI (unmatched) |
| [B17 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J4 GATORGATOR_MINI (unmatched) |
| [B18 · Contact · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0398](../functional_block_connector_contact/example/example_0398/README.md) | J5 GATORGATOR_MINI (unmatched) |
| [B19 · Contact · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0397](../functional_block_connector_contact/example/example_0397/README.md) | J6 GATORGATOR_MINI (unmatched) |
| [B20 · Contact · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0396](../functional_block_connector_contact/example/example_0396/README.md) | J7 GATORGATOR_MINI (unmatched) |
| [B21 · Contact · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0e3c4&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0395](../functional_block_connector_contact/example/example_0395/README.md) | J8 GATORGATOR_MINI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

21 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
