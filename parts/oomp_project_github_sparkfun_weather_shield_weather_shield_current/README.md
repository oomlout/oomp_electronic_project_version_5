# Hardware/Weather Shield_V12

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

OOMP matched **30 of 45 eligible references (66.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C8 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C14 | 2 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R11, R12, R13, R14, R15, R16 | 9 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R9, R17 | 6 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_3900_ohm`](https://oom.lt/electronic_resistor_0603_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| U3 | 1 | [`electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8`](https://oom.lt/electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D6 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D7 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D8 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D9 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| D10 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| J1 | GP-735 | GP-635T | No supported OOMP component family could be inferred. |
| JP9-DNP0 | RJ11-RAIN | RJ11-6 | No supported OOMP component family could be inferred. |
| JP10-DNP0 | RJ11-WIND | RJ11-6 | No supported OOMP component family could be inferred. |
| Q1 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 200mA/50V | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| U4 | MPL3115A2LGA8 | LGA8 | No supported OOMP component family could be inferred. |
| U5 | SI7021 | SI7021 | No supported OOMP component family could be inferred. |
| U6 | 3.3V/150mA | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Weather_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_weather_shield_weather_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [weather](../../navigation/board_pattern/sensor/environmental/weather/README.md) / [example_0002](../board_pattern_sensor_environmental_weather/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Weather Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0371/README.md) · [UART](../interface_digital_uart/example/example_0194/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0011/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0011/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0168/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0282/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0317/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0209/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0328/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0222/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0283/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Voltage divider](#circuit-1) | [Transient suppression](#circuit-2) | [Activity](#circuit-3) | [Bus channel](#circuit-4) | [Linear regulator](#circuit-5) | [Environmental sensor](#circuit-6) | [Environmental sensor](#circuit-7) | [Optical sensor](#circuit-8) | [Capacitor](#circuit-9) | [Rail bias](#circuit-10) | [Strap](#circuit-11) | [Arduino shield](#circuit-12) | [Contact](#circuit-13) | [Power header](#circuit-14) | [Modular](#circuit-15) | [Switch](#circuit-16) | [3.3V rail bypass](#circuit-17)

<a name="circuit-1"></a>
### Voltage divider · R8 · 3.9K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Voltage divider · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [voltage_divider](../../navigation/functional_block/analog/voltage_divider/README.md) / [example_0003](../functional_block_analog_voltage_divider/example/example_0003/README.md) | [R8 3.9K](https://oom.lt/electronic_resistor_0603_3900_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Transient suppression · 3 × 250mA/100V

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Transient suppression · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0050](../functional_block_protection_transient_suppression/example/example_0050/README.md) | D5 250mA/100V (unmatched) · D6 250mA/100V (unmatched) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Transient suppression · D7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0051](../functional_block_protection_transient_suppression/example/example_0051/README.md) | D7 250mA/100V (unmatched) · D8 250mA/100V (unmatched) · [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Transient suppression · D9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0052](../functional_block_protection_transient_suppression/example/example_0052/README.md) | D9 250mA/100V (unmatched) · D10 250mA/100V (unmatched) · [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Activity · BLUE · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0562](../functional_block_indicator_activity/example/example_0562/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0563](../functional_block_indicator_activity/example/example_0563/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Bus channel · 2 × 200mA/50V

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0085](../functional_block_level_translation_mosfet_bus_channel/example/example_0085/README.md) | Q1 200mA/50V (unmatched) · [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B8 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0086](../functional_block_level_translation_mosfet_bus_channel/example/example_0086/README.md) | Q2 200mA/50V (unmatched) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-5"></a>
### Linear regulator · U6 · 3.3V/150mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Linear regulator · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0008](../functional_block_power_supply_linear_regulator_mic5205/example/example_0008/README.md)<br>↳ Input bypass · C13 10uF · VIN to GND<br>↳ Output bypass · C14 10uF · 3.3V to GND | U6 3.3V/150mA (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) · [C14 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-6"></a>
### Environmental sensor · U4 · MPL3115A2LGA8

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Environmental sensor · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [mpl3115a2](../../navigation/functional_block/sensor/environmental/mpl3115a2/README.md) / [example_0003](../functional_block_sensor_environmental_mpl3115a2/example/example_0003/README.md)<br>↳ Local bypass · C7 0.1uF · 3.3V to GND (inferred, 2.83 mm)<br>↳ Local bypass · C8 1.0uF · 3.3V to GND | U4 MPL3115A2LGA8 (unmatched) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B28 · Local bypass for U4 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Environmental sensor · U5 · SI7021

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Environmental sensor · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [si7021](../../navigation/functional_block/sensor/environmental/si7021/README.md) / [example_0003](../functional_block_sensor_environmental_si7021/example/example_0003/README.md)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND | U5 SI7021 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Optical sensor · U3 · ALS-PT19

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Optical sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [alspt19](../../navigation/functional_block/sensor/optical/alspt19/README.md) / [example_0002](../functional_block_sensor_optical_alspt19/example/example_0002/README.md) | [U3 ALS-PT19](https://oom.lt/electronic_sensor_ambient_light_phototransistor_0603_everlight_als_pt19_315c_l177_tr8) |

<a name="circuit-9"></a>
### Capacitor · C6 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1078](../functional_block_analog_capacitor/example/example_1078/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Rail bias · 3 × 1K · 2 × 4.7K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1284](../functional_block_analog_rail_bias/example/example_1284/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1285](../functional_block_analog_rail_bias/example/example_1285/README.md) | [R12 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B16 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1286](../functional_block_analog_rail_bias/example/example_1286/README.md) | [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1287](../functional_block_analog_rail_bias/example/example_1287/README.md) | [R16 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1288](../functional_block_analog_rail_bias/example/example_1288/README.md) | [R17 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B19 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1289](../functional_block_analog_rail_bias/example/example_1289/README.md) | [R9 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-11"></a>
### Strap · JP1 · JUMPER-PAD-2-NO

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0671](../functional_block_configuration_strap/example/example_0671/README.md) | JP1 JUMPER-PAD-2-NO (unmatched) |

<a name="circuit-12"></a>
### Arduino shield · U1 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0040](../functional_block_connector_arduino/example/example_0040/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-13"></a>
### Contact · J1 · GP-735

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Contact · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0170](../functional_block_connector_contact/example/example_0170/README.md) | J1 GP-735 (unmatched) |

<a name="circuit-14"></a>
### Power header · JP2 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1906](../functional_block_connector_header/example/example_1906/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 External Batt Bckup](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-15"></a>
### Modular · RJ11-RAIN · RJ11-WIND

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Modular · JP9-DNP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0019](../functional_block_connector_modular/example/example_0019/README.md) | JP9-DNP0 RJ11-RAIN (unmatched) |
| [B25 · Modular · JP10-DNP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0020](../functional_block_connector_modular/example/example_0020/README.md) | JP10-DNP0 RJ11-WIND (unmatched) |

<a name="circuit-16"></a>
### Switch · S2 · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0527](../functional_block_input_switch/example/example_0527/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) |

<a name="circuit-17"></a>
### 3.3V rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1148](../functional_block_power_supply_bypass/example/example_1148/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R8 and R7 divide VIN for BATT_LVL. Check the optional wind and rain sockets and S2 GPS routing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 150 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B21) | Arduino weather sensors | HV_SCL, HV_SDA and serial pairs accompany light, wind, rain and battery sensing. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B23) | Backup rail | V_BATT and ground share the backup contacts. |
<!-- catalogue-blocks:end -->
