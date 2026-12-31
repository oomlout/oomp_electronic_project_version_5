# Hardware/SparkFun_ENS160_BME280_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 26 eligible references (96.2%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 72 other references. The PCB contains 67 footprints. The last render placed 18 component models. Check model coverage for INT0, U3, U1, U2. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C6 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C5 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| INT0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| J1, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PWR0 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R6, R7, R8 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13, R14 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U3 | 1 | [`electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280`](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) | Catalogue order code or supplier number, footprint and pad count agree. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | ENS160 | LGA-9 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Environmental_Combo_Breakout_ENS160_BME280_QWIIC)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [multi_parameter](../../navigation/board_pattern/sensor/environmental/multi_parameter/README.md) / [example_0005](../board_pattern_sensor_environmental_multi_parameter/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun ENS160 BME280 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0589/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0144/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0078/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0275/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0526/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0325/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0526/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0348/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0452/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST](#circuit-1) | [Pullups · I²C](#circuit-2) | [Indicator](#circuit-3) | [Linear regulator](#circuit-4) | [Environmental sensor](#circuit-5) | [Environmental sensor](#circuit-6) | [Address bias](#circuit-7) | [Rail bias](#circuit-8) | [Address](#circuit-9) | [Data only header](#circuit-10)

<a name="circuit-1"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0124](../functional_block_connector_i2c_qwiic/example/example_0124/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Pullups · I²C · R13 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0243](../functional_block_communication_i2c_pullups/example/example_0243/README.md) | [R13 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R14 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### Indicator · PWR0 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0281](../functional_block_indicator_status_power/example/example_0281/README.md) | [PWR0 RED](https://oom.lt/electronic_led_0603_red) · [R2 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U1 · AP2127K-1.8V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0030](../functional_block_power_supply_linear_regulator_ap2127/example/example_0030/README.md)<br>↳ Input bypass · C2 1.0uF · 3.3V to GND<br>↳ Output bypass · C5 1.0uF · 1.8V to GND | [U1 AP2127K-1.8V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-5"></a>
### Environmental sensor · U3 · BME280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Environmental sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [example_0014](../functional_block_sensor_environmental_bme280/example/example_0014/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND<br>↳ Local bypass · C6 0.1uF · 3.3V to GND | [U3 BME280](https://oom.lt/electronic_ic_sensor_humidity_pressure_temperature_lga_8_bosch_sensortec_bme280) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Environmental sensor · U2 · ENS160

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Environmental sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ens160](../../navigation/functional_block/sensor/environmental/ens160/README.md) / [example_0002](../functional_block_sensor_environmental_ens160/example/example_0002/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.78 mm)<br>↳ Local bypass · C4 10uF · 1.8V to GND (inferred, 1.60 mm) | U2 ENS160 (unmatched) |
| [B15 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1223](../functional_block_power_supply_bypass/example/example_1223/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Local bypass for U2 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1224](../functional_block_power_supply_bypass/example/example_1224/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0402_10_micro_farad) |

<a name="circuit-7"></a>
### Address bias · 2 × 10k · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0069](../functional_block_configuration_address_bias/example/example_0069/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B10 · Address bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0070](../functional_block_configuration_address_bias/example/example_0070/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B11 · Address bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0071](../functional_block_configuration_address_bias/example/example_0071/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-8"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1564](../functional_block_analog_rail_bias/example/example_1564/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1643](../functional_block_analog_rail_bias/example/example_1643/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-9"></a>
### Address · JUMPER-SMT_2_NO_SILK · JUMPER-SMT_3_1-NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Address · BME_ADR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0210](../functional_block_configuration_address/example/example_0210/README.md) | BME_ADR0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B13 · Address · ENS_ADR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0211](../functional_block_configuration_address/example/example_0211/README.md) | ENS_ADR0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-10"></a>
### Data only header · INT0 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Data only header · INT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2347](../functional_block_connector_header/example/example_2347/README.md)<br>INT0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [INT0 CONN_01PTH_NO_SILK_STAND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
