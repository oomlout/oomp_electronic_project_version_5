# Hardware/Sparkfun_MiP_ProMini-Pack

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

OOMP matched **29 of 35 eligible references (82.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 49 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C10 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5, JP8, JP9 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP10 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | 8MHz | RESONATOR-SMD | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TS3USB221A | QFN-10-RSE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MiP_ProMini-Pack)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [example_0007](../board_pattern_mcu_breakout_avr/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Sparkfun Mi P Pro Mini Pack modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0114/README.md) · [UART](../interface_digital_uart/example/example_0142/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0207/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0240/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0165/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0247/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0170/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0220/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0091/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0088/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Uart](#circuit-1) | [Reset](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Rail bias](#circuit-6) | [Reference filter](#circuit-7) | [Resonator](#circuit-8) | [Strap](#circuit-9) | [Data only header](#circuit-10) | [I²C header](#circuit-11) | [Data only header](#circuit-12) | [Return only header](#circuit-13) | [Selectable power rows header](#circuit-14) | [SPI header](#circuit-15) | [UART header](#circuit-16) | [Data only · JST](#circuit-17) | [Overcurrent](#circuit-18)

<a name="circuit-1"></a>
### Uart · U3 · TS3USB221A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [multiplexer](../../navigation/functional_block/communication/uart/multiplexer/README.md) / [example_0001](../functional_block_communication_uart_multiplexer/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · VCC to GND (inferred, 1.18 mm) | U3 TS3USB221A (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ5 D2 Jumper (unmatched) |
| [B27 · Local bypass for U3 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1238](../functional_block_power_supply_bypass/example/example_1238/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0133](../functional_block_programming_reset/example/example_0133/README.md) | S1 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Activity · GREEN · Green

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0501](../functional_block_indicator_activity/example/example_0501/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0505](../functional_block_indicator_activity/example/example_0505/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0015](../functional_block_controller_microcontroller_atmega328/example/example_0015/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND (inferred, 2.83 mm) | U1 ATMEGA328 (unmatched) |
| [B26 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1238](../functional_block_power_supply_bypass/example/example_1238/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_mic5205/example/example_0005/README.md)<br>↳ Input bypass · C19 10uF · VIN to GND<br>↳ Output bypass · C10 0.1uF · VCC to GND<br>↳ Output bypass · C13 10uF · VCC to GND | U2 MIC5205 (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-6"></a>
### Rail bias · 2 × DNP

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1197](../functional_block_analog_rail_bias/example/example_1197/README.md) | R1 DNP (unmatched) |
| [B8 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1198](../functional_block_analog_rail_bias/example/example_1198/README.md) | R3 DNP (unmatched) |

<a name="circuit-7"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0011](../functional_block_analog_reference_filter/example/example_0011/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Resonator · Q1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0024](../functional_block_clock_resonator/example/example_0024/README.md) | Q1 8MHz (unmatched) |

<a name="circuit-9"></a>
### Strap · 4 × JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0626](../functional_block_configuration_strap/example/example_0626/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B12 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0627](../functional_block_configuration_strap/example/example_0627/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B13 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0628](../functional_block_configuration_strap/example/example_0628/README.md) | SJ3 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B14 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0629](../functional_block_configuration_strap/example/example_0629/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-10"></a>
### Data only header · JP10 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Data only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1740](../functional_block_connector_header/example/example_1740/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP10 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### I²C header · JP2 · 2 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2226](../functional_block_connector_header/example/example_2226/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Data only header · JP3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1741](../functional_block_connector_header/example/example_1741/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-13"></a>
### Return only header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Return only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1742](../functional_block_connector_header/example/example_1742/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP4 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B19 · Return only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1742](../functional_block_connector_header/example/example_1742/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [JP5 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-14"></a>
### Selectable power rows header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Selectable power rows header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1743](../functional_block_connector_header/example/example_1743/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP8 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B21 · Selectable power rows header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1744](../functional_block_connector_header/example/example_1744/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP9 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-15"></a>
### SPI header · JP6 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B22 · SPI header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1745](../functional_block_connector_header/example/example_1745/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-16"></a>
### UART header · 12 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · UART header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2228](../functional_block_connector_header/example/example_2228/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B25 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0014](../functional_block_connector_uart/example/example_0014/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-17"></a>
### Data only · JST · JP11 · 4 pads · 1.5 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Data only · JST · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0089](../functional_block_connector_jst/example/example_0089/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [jst](../../navigation/functional_block/connector/data/jst/README.md) / [1_5_mm](../../navigation/functional_block/connector/data/jst/1_5_mm/README.md) | [JP11 M04JST](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-18"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0034](../functional_block_protection_overcurrent/example/example_0034/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes programming UART and DTR. JP11 takes MiP serial. JP7 exposes the common UART and JP6 SPI. JP4 and JP5 carry only ground. SJ5 links D2 to SELECT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 179 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B15) | Control and status | Use the control or status pins · Exposes SELECT · connects to R5 10K / SJ5 D2 Jumper |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | A4 and A5 | These two analog pins also support the I2C pair. Both have a resistor to VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Additional analog inputs | A6 and A7 extend the A0 to A3 row on JP6. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Ground access | Connect the common return · Exposes GND |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Ground access | Connect the common return · Exposes GND |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B20) | Selectable power rows | Pins 1 to 4 connect to SJ4 and pins 5 to 8 to SJ2. Both groups have VIN and VCC options. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable power rows | Pins 1 to 4 connect to SJ3 and pins 5 to 8 to SJ1. Both groups have VIN and VCC options. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / C2 0.1uF |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B23) | UART serial | Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / U3 TS3USB221A |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RXI_PROG, TXO_PROG, VCC · connects to C2 0.1uF / R8 1K |
<!-- catalogue-blocks:end -->
