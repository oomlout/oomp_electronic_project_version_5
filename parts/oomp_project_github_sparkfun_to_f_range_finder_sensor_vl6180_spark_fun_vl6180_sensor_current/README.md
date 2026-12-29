# Hardware/SparkFun_VL6180_Sensor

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

OOMP matched **16 of 18 eligible references (88.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5, R6 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | VL6180 | VL6180 | No supported OOMP component family could be inferred. |
| U3 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ToF_Range_Finder_Sensor-VL6180)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [distance](../../navigation/board_pattern/sensor/optical/distance/README.md) / [time_of_flight](../../navigation/board_pattern/sensor/optical/distance/time_of_flight/README.md) / [example_0006](../board_pattern_sensor_optical_distance_time_of_flight/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun VL6180 Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0191/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0082/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0107/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0143/README.md) |

**Still to verify** · Confirm functional roles, device identity and assembly options from the source.

[Pullups · I²C](#circuit-1) | [Bus channel](#circuit-2) | [Linear regulator](#circuit-3) | [Optical sensor](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [GPIO header](#circuit-7) | [2.8V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Pullups · I²C · R5 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0138](../functional_block_communication_i2c_pullups/example/example_0138/README.md) | [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · SJ1 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |

<a name="circuit-2"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0079](../functional_block_level_translation_mosfet_bus_channel/example/example_0079/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0080](../functional_block_level_translation_mosfet_bus_channel/example/example_0080/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R2 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U3 · MIC5219 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_mic5219/example/example_0002/README.md)<br>↳ Input bypass · C4 0.1uF · VCC to GND | U3 MIC5219 3.3V (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Optical sensor · U1 · VL6180

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [vl6180](../../navigation/functional_block/sensor/optical/vl6180/README.md) / [example_0002](../functional_block_sensor_optical_vl6180/example/example_0002/README.md) | U1 VL6180 (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 2 × 47k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1056](../functional_block_analog_rail_bias/example/example_1056/README.md) | [R1 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |
| [B7 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1057](../functional_block_analog_rail_bias/example/example_1057/README.md) | [R4 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) |

<a name="circuit-6"></a>
### Resistor · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0626](../functional_block_analog_resistor/example/example_0626/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0627](../functional_block_analog_resistor/example/example_0627/README.md) | [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### GPIO header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1600](../functional_block_connector_header/example/example_1600/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### 2.8V rail bypass · 0.1uF · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 2.8V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1003](../functional_block_power_supply_bypass/example/example_1003/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · 2.8V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1004](../functional_block_power_supply_bypass/example/example_1004/README.md) | [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 50 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
