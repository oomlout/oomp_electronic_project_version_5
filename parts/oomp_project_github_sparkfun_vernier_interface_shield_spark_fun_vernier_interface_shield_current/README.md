# Hardware/SparkFun_Vernier_Interface_Shield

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

OOMP matched **26 of 39 eligible references (66.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9, JP10 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R6, R7, R11, R12, R13, R15, R17, R18, R20 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R8, R9, R10 | 6 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R16 | 2 | [`electronic_resistor_0603_15000_ohm`](https://oom.lt/electronic_resistor_0603_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | Male | 1X10_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | Male | 1X08_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP4 | Male | 1X06_SMD_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP5 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP6 | BTA | BTA | No supported OOMP component family could be inferred. |
| JP7 | BTD | BTD | No supported OOMP component family could be inferred. |
| JP8 | BTD | BTD | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| S3 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S4 | D12 | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | 74HC4052SO | SO16 | No supported OOMP component family could be inferred. |
| U2 | LMV358SOICT | SO08-TIGHT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Vernier_Interface_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_vernier_interface_shield_spark_fun_vernier_interface_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface_shield](../../navigation/board_pattern/interface_shield/README.md) / [analog](../../navigation/board_pattern/interface_shield/analog/README.md) / [example_0001](../board_pattern_interface_shield_analog/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Vernier Interface Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0290/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0217/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0252/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0095/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0092/README.md) |

[Amplifier](#circuit-1) | [Reset](#circuit-2) | [Activity](#circuit-3) | [Multiplexer](#circuit-4) | [Rail bias](#circuit-5) | [GPIO header](#circuit-6) | [Contact](#circuit-7) | [Data only header](#circuit-8) | [Power header](#circuit-9) | [Power and data header](#circuit-10) | [Switch](#circuit-11) | [5V rail bypass](#circuit-12)

<a name="circuit-1"></a>
### Amplifier · U2 · LMV358SOICT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0019](../functional_block_analog_amplifier/example/example_0019/README.md) | U2 LMV358SOICT (unmatched) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R3 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R4 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R9 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R10 20k](https://oom.lt/electronic_resistor_0603_20000_ohm) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Reset · S3 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0136](../functional_block_programming_reset/example/example_0136/README.md) | S3 Reset (unmatched) · [R20 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Activity · LED1 · LED5MM

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0511](../functional_block_indicator_activity/example/example_0511/README.md) | LED1 LED5MM (unmatched) · [R19 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Multiplexer · U1 · 74HC4052SO

A multiplexer selects one of several analog inputs and routes it to a shared output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Multiplexer · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [multiplexer](../../navigation/functional_block/analog/multiplexer/README.md) / [74hc4052](../../navigation/functional_block/analog/multiplexer/74hc4052/README.md) / [example_0001](../functional_block_analog_multiplexer_74hc4052/example/example_0001/README.md) | U1 74HC4052SO (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 4 × 10K · 2 × 15K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1212](../functional_block_analog_rail_bias/example/example_1212/README.md) | [R13 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1214](../functional_block_analog_rail_bias/example/example_1214/README.md) | [R15 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1215](../functional_block_analog_rail_bias/example/example_1215/README.md) | [R17 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1216](../functional_block_analog_rail_bias/example/example_1216/README.md) | [R18 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1217](../functional_block_analog_rail_bias/example/example_1217/README.md) | [R14 15K](https://oom.lt/electronic_resistor_0603_15000_ohm) |
| [B10 · Rail bias · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1213](../functional_block_analog_rail_bias/example/example_1213/README.md) | [R16 15K](https://oom.lt/electronic_resistor_0603_15000_ohm) |

<a name="circuit-6"></a>
### GPIO header · 10 pads · 2.54 mm · 3 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0035](../functional_block_connector_arduino/example/example_0035/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 Male (unmatched) |
| [B17 · GPIO header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1766](../functional_block_connector_header/example/example_1766/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP10 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B20 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1769](../functional_block_connector_header/example/example_1769/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP2 Male (unmatched) |

<a name="circuit-7"></a>
### Contact · 2 × BTA · 2 × BTD

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0137](../functional_block_connector_contact/example/example_0137/README.md) | JP5 BTA (unmatched) |
| [B13 · Contact · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0138](../functional_block_connector_contact/example/example_0138/README.md) | JP6 BTA (unmatched) |
| [B14 · Contact · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0139](../functional_block_connector_contact/example/example_0139/README.md) | JP7 BTD (unmatched) |
| [B15 · Contact · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0140](../functional_block_connector_contact/example/example_0140/README.md) | JP8 BTD (unmatched) |

<a name="circuit-8"></a>
### Data only header · 2 × 6 pads · 2.54 mm · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Data only header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1765](../functional_block_connector_header/example/example_1765/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP11 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B19 · Data only header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1768](../functional_block_connector_header/example/example_1768/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP12 Male](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B22 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1771](../functional_block_connector_header/example/example_1771/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP4 Male (unmatched) |

<a name="circuit-9"></a>
### Power header · JP9 · 3 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1767](../functional_block_connector_header/example/example_1767/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP9 M031X03_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-10"></a>
### Power and data header · JP3 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1770](../functional_block_connector_header/example/example_1770/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 Male (unmatched) |

<a name="circuit-11"></a>
### Switch · S4 · D12

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Switch · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0515](../functional_block_input_switch/example/example_0515/README.md) | S4 D12 (unmatched) |

<a name="circuit-12"></a>
### 5V rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · 5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · 5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=46b6bf&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 switches AUTOID, VRES and digital signals onto A5 and A4. U2 conditions AS1_AN1 and AS2_AN1 for A1 and A3.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 144 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Arduino multiplexer control | MUX_A0 and MUX_A1 accompany digital I/O and ground. SCL, SDA and AREF have no peers. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | 0 and 1 reach JP2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B17) | Digital I/O | 12 reaches S4 and 13 reaches LED1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Power rails | Shared contacts on 5V, GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B19) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B20) | Digital I/O | The D1 and D2 I/O lines accompany shared contacts 0 and 1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Power and control | IOREF, RESET, VIN and rails reach JP1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Sensor channels | A1/A3 reach U2, A4/A5 reach U1 and AS1_AN2 and AS2_AN2 pass directly. |
<!-- catalogue-blocks:end -->
