# Hardware/BlueSMiRF-ChipAnt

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R7, R8, R9 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | BLUETOOTH-RN41 | RN41 | No supported OOMP component family could be inferred. |
| U3 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BlueSMiRF)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [uart](../../navigation/board_pattern/radio/uart/README.md) / [example_0001](../board_pattern_radio_uart/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Blue SMi RF Chip Ant modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0164/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0238/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0273/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0186/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0193/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0246/README.md) |

[Bus channel](#circuit-1) | [Activity](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Radio](#circuit-7) | [Strap](#circuit-8) | [GPIO header](#circuit-9) | [UART header](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Bus channel · 2 × MOSFET-NCHANNELSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0005](../functional_block_level_translation_bus_channel/example/example_0005/README.md) | Q1 MOSFET-NCHANNELSMD (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [example_0006](../functional_block_level_translation_bus_channel/example/example_0006/README.md) | Q2 MOSFET-NCHANNELSMD (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Activity · Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0503](../functional_block_indicator_activity/example/example_0503/README.md) | [D2 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0504](../functional_block_indicator_activity/example/example_0504/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U3 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0064](../functional_block_power_supply_linear_regulator/example/example_0064/README.md)<br>↳ Input bypass · C1 10uF · VCC to GND<br>↳ Output bypass · C3 10uF · 3.3V to GND | U3 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C4 · 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1005](../functional_block_analog_capacitor/example/example_1005/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · R9 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1196](../functional_block_analog_rail_bias/example/example_1196/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0702](../functional_block_analog_resistor/example/example_0702/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0703](../functional_block_analog_resistor/example/example_0703/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Radio · U1 · BLUETOOTH-RN41

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rn41](../../navigation/functional_block/communication/radio/rn41/README.md) / [example_0001](../functional_block_communication_radio_rn41/example/example_0001/README.md) | U1 BLUETOOTH-RN41 (unmatched) |

<a name="circuit-8"></a>
### Strap · SJ1 · SOLDERJUMPERNO

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0625](../functional_block_configuration_strap/example/example_0625/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

<a name="circuit-9"></a>
### GPIO header · JP2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1732](../functional_block_connector_header/example/example_1732/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | [JP2 M01SMDNS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1807](../functional_block_connector_header/example/example_1807/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### Test contacts · TP1 · TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0689](../functional_block_test_contact/example/example_0689/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 and Q2 shift TX and RTS. RX and CTS use series resistors. SJ1 links CTS to RTS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | PIO4 reaches U1 and R9. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | RX_5V and CTS_5V use R5 and R2. TX_5V and RTS_5V cross Q1 and Q2. |
<!-- catalogue-blocks:end -->
