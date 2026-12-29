# Hardware/MicroMod_Environmental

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

OOMP matched **16 of 21 eligible references (76.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C5, C6, C7 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_4_7_ohm`](https://oom.lt/electronic_resistor_0603_4_7_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD_FUNCTION_STANDARD | M.2-CARD-E-22_FUNCTION_STANDARD | No supported OOMP component family could be inferred. |
| U1 | SGP40 | SGP40 | No supported OOMP component family could be inferred. |
| U2 | EEPROM | SO08 | No supported OOMP component family could be inferred. |
| U3 | SHTC3 | SHTC3 | No supported OOMP component family could be inferred. |
| U5 | STC31 | STC31 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Environmental_Sensor_Function_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0006](../board_pattern_sensor_environmental_multi_parameter/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Environmental modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0592/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0276/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0471/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0527/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0328/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0529/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0351/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0455/README.md) |

[Pullups · I²C](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [Environmental sensor](#circuit-4) | [Environmental sensor](#circuit-5) | [Environmental sensor](#circuit-6) | [Capacitor](#circuit-7) | [Rail bias](#circuit-8) | [Address](#circuit-9) | [Contact](#circuit-10) | [Eeprom](#circuit-11)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0244](../functional_block_communication_i2c_pullups/example/example_0244/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-2"></a>
### Indicator · LED1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0362](../functional_block_indicator_status_power/example/example_0362/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR\0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### Linear regulator · U4 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0117](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0117/README.md)<br>↳ Input bypass · C6 1.0uF · VCC to GND<br>↳ Output bypass · C5 1.0uF · 3.3V to GND | [U4 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Environmental sensor · U1 · SGP40

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [sgp40](../../navigation/functional_block/sensor/environmental/sgp40/README.md) / [example_0002](../functional_block_sensor_environmental_sgp40/example/example_0002/README.md) | U1 SGP40 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Environmental sensor · U3 · SHTC3

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Environmental sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [shtc3](../../navigation/functional_block/sensor/environmental/shtc3/README.md) / [example_0004](../functional_block_sensor_environmental_shtc3/example/example_0004/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND | U3 SHTC3 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Environmental sensor · U5 · STC31

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Environmental sensor · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [stc31](../../navigation/functional_block/sensor/environmental/stc31/README.md) / [example_0002](../functional_block_sensor_environmental_stc31/example/example_0002/README.md)<br>↳ Local bypass · C2 1.0uF · 3.3V to GND | U5 STC31 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · C7 · 1.0uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1765](../functional_block_analog_capacitor/example/example_1765/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Rail bias · 100k · 10k + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1565](../functional_block_analog_rail_bias/example/example_1565/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1568](../functional_block_analog_rail_bias/example/example_1568/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1566](../functional_block_analog_rail_bias/example/example_1566/README.md) | [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1567](../functional_block_analog_rail_bias/example/example_1567/README.md) | [R5 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) |
| [B12 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2098](../functional_block_analog_rail_bias/example/example_2098/README.md) | [R7 4.7](https://oom.lt/electronic_resistor_0603_4_7_ohm) |

<a name="circuit-9"></a>
### Address · 3 × JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Address · UNK0X2A0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0214](../functional_block_configuration_address/example/example_0214/README.md) | UNK0X2A0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B14 · Address · UNK0X2B0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0215](../functional_block_configuration_address/example/example_0215/README.md) | UNK0X2B0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B15 · Address · UNK0X2C0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0216](../functional_block_configuration_address/example/example_0216/README.md) | UNK0X2C0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-10"></a>
### Contact · J1 · MICROMOD_FUNCTION_STANDARD

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0346](../functional_block_connector_contact/example/example_0346/README.md) | J1 MICROMOD_FUNCTION_STANDARD (unmatched) |

<a name="circuit-11"></a>
### Eeprom · U2 · EEPROM

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Eeprom · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92a57e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0012](../functional_block_memory_eeprom/example/example_0012/README.md) | U2 EEPROM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 118 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
