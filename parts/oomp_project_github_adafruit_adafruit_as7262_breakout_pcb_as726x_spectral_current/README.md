# AS726x-Spectral_REV-D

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

OOMP matched **18 of 22 eligible references (81.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| EXT_LED0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FTDI1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$2, U$3, U$22, U$23 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | L130-5780001400001 | EVERLIGHT_45-21 | Component family was inferred, but package size was not. |
| D3 | IN4148 | SOD-323 | Component family was inferred, but package size was not. |
| U1 | AT25SF041-SSHD-B | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | AS7262-BLGT | AS726X_LGA20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AS7262-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [spectral](../../navigation/board_pattern/sensor/optical/spectral/README.md) / [example_0007](../board_pattern_sensor_optical_spectral/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="AS726x Spectral modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0976/README.md) · [SPI](../interface_digital_spi/example/example_0428/README.md) · [UART](../interface_digital_uart/example/example_0505/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0882/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0552/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0875/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0600/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0782/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0353/README.md) |

**Still to verify** · Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.

[I²C level shift](#circuit-1) | [Mode](#circuit-2) | [LED](#circuit-3) | [Linear regulator](#circuit-4) | [Optical sensor](#circuit-5) | [Diode](#circuit-6) | [Rail bias](#circuit-7) | [Power and data header](#circuit-8) | [Status](#circuit-9) | [Flash](#circuit-10) | [3.3V rail bypass](#circuit-11) | [Test contacts](#circuit-12)

<a name="circuit-1"></a>
### I²C level shift · Q3 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C level shift · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0049](../functional_block_level_translation_mosfet_dual_i2c/example/example_0049/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) · [R8 10k](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-2"></a>
### Mode · UART0 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · UART0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0041](../functional_block_configuration_mode/example/example_0041/README.md) | UART0 SOLDERJUMPER (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### LED · D1 · L130-5780001400001

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LED · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [illumination](../../navigation/functional_block/illumination/README.md) / [led](../../navigation/functional_block/illumination/led/README.md) / [example_0001](../functional_block_illumination_led/example/example_0001/README.md)<br>EXT_LED0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | D1 L130-5780001400001 (unmatched) · LED0 SOLDERJUMPERCLOSED (unmatched) · [EXT_LED0 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-4"></a>
### Linear regulator · U3 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [example_0034](../functional_block_power_supply_linear_regulator_mic522533/example/example_0034/README.md)<br>↳ Input bypass · C3 10uF · VIN to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C4 0.1uF · 3.3V to GND | [U3 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Optical sensor · U2 · AS7262-BLGT

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [as726x](../../navigation/functional_block/sensor/optical/as726x/README.md) / [example_0001](../functional_block_sensor_optical_as726x/example/example_0001/README.md)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND | U2 AS7262-BLGT (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Diode · D3 · IN4148

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0291](../functional_block_analog_diode/example/example_0291/README.md) | D3 IN4148 (unmatched) |

<a name="circuit-7"></a>
### Rail bias · R7 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0693](../functional_block_analog_rail_bias/example/example_0693/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-8"></a>
### Power and data header · 2 × 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · FTDI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1222](../functional_block_connector_header/example/example_1222/README.md)<br>FTDI1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [FTDI1 HEADER-1X7ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1223](../functional_block_connector_header/example/example_1223/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 HEADER-1X7ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-9"></a>
### Status · D2 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Status · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0353](../functional_block_indicator_status/example/example_0353/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0805_green) |

<a name="circuit-10"></a>
### Flash · U1 · AT25SF041-SSHD-B

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flash · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0032](../functional_block_memory_flash/example/example_0032/README.md) | U1 AT25SF041-SSHD-B (unmatched) |

<a name="circuit-11"></a>
### 3.3V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0783](../functional_block_power_supply_bypass/example/example_0783/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-12"></a>
### Test contacts · 4 × PTR1TP15R

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0422](../functional_block_test_contact/example/example_0422/README.md) | TP1 PTR1TP15R (unmatched) |
| [B14 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0423](../functional_block_test_contact/example/example_0423/README.md) | TP2 PTR1TP15R (unmatched) |
| [B15 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0424](../functional_block_test_contact/example/example_0424/README.md) | TP3 PTR1TP15R (unmatched) |
| [B16 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0425](../functional_block_test_contact/example/example_0425/README.md) | TP4 PTR1TP15R (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

UART0 selects the shared RX/SCL and TX/SDA interface. Q3 translates both lines. U2 CSN_EE selects U1 flash. LED0 links D1 to LED_DRV.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 91 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check C1. Its 10uF value and 3.3V bypass placement conflict with the resistor symbol.
<!-- catalogue-blocks:end -->
