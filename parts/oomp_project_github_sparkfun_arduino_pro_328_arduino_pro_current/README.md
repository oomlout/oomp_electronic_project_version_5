# Hardware/Arduino-Pro-v16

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

OOMP matched **23 of 34 eligible references (67.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R6 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$3, U$9, U$10 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | BUZZER | BUZZER-12MM-NS-KIT | No supported OOMP component family could be inferred. |
| F1 | 500mA-PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP3 | ISP | 2X3 | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACKPTH | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| JP9 | Program | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | RESONATORSMD | RESONATOR-SMD | Component family was inferred, but package size was not. |
| S1 | Select | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_Pro_328)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [example_0006](../board_pattern_mcu_breakout_avr/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Arduino Pro modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0082/README.md) · [UART](../interface_digital_uart/example/example_0106/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0156/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0182/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0118/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0190/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0162/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0068/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0067/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Reference filter](#circuit-6) | [Resistor](#circuit-7) | [Buzzer](#circuit-8) | [Resonator](#circuit-9) | [Power · JST](#circuit-10) | [Data only header](#circuit-11) | [GPIO header](#circuit-12) | [Power header](#circuit-13) | [SPI header](#circuit-14) | [Power and data header](#circuit-15) | [Power](#circuit-16) | [Uart](#circuit-17) | [VCC rail bypass](#circuit-18) | [Rail selector](#circuit-19) | [Isp](#circuit-20) | [Overcurrent](#circuit-21)

<a name="circuit-1"></a>
### Reset · S2 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0125](../functional_block_programming_reset/example/example_0125/README.md) | S2 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · SJ1 SOLDERJUMPERNC3 (unmatched) |

<a name="circuit-2"></a>
### Activity · D3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0460](../functional_block_indicator_activity/example/example_0460/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-3"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0194](../functional_block_indicator_status_power/example/example_0194/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0013](../functional_block_controller_microcontroller_atmega328/example/example_0013/README.md)<br>↳ Local bypass · C10 0.1uF · VCC to GND (inferred, 2.73 mm)<br>↳ Local bypass · C3 0.1uF · VCC to GND | U1 ATMEGA328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · Local bypass for U1 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0052](../functional_block_power_supply_linear_regulator/example/example_0052/README.md)<br>↳ Input bypass · C19 10uF · VIN to GND | U2 3.3V (unmatched) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-6"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0010](../functional_block_analog_reference_filter/example/example_0010/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0633](../functional_block_analog_resistor/example/example_0633/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B8 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0634](../functional_block_analog_resistor/example/example_0634/README.md) | [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-8"></a>
### Buzzer · B1 · BUZZER

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Buzzer · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0009](../functional_block_audio_buzzer/example/example_0009/README.md) | B1 BUZZER (unmatched) |

<a name="circuit-9"></a>
### Resonator · Q1 · RESONATORSMD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0022](../functional_block_clock_resonator/example/example_0022/README.md) | Q1 RESONATORSMD (unmatched) |

<a name="circuit-10"></a>
### Power · JST · JP1 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0046](../functional_block_connector_battery/example/example_0046/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP1 LiPo (unmatched) |

<a name="circuit-11"></a>
### Data only header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1633](../functional_block_connector_header/example/example_1633/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J2 Analog](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### GPIO header · J1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1634](../functional_block_connector_header/example/example_1634/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J1 Digital](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-13"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1635](../functional_block_connector_header/example/example_1635/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 External](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Power header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1636](../functional_block_connector_header/example/example_1636/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP7 External](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-14"></a>
### SPI header · J3 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · SPI header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1637](../functional_block_connector_header/example/example_1637/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J3 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-15"></a>
### Power and data header · J4 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power and data header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1638](../functional_block_connector_header/example/example_1638/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J4 POWER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-16"></a>
### Power · JP4 · POWER_JACKPTH

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0017](../functional_block_connector_power/example/example_0017/README.md) | JP4 POWER_JACKPTH (unmatched) |

<a name="circuit-17"></a>
### Uart · JP9 · Program

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Uart · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0011](../functional_block_connector_uart/example/example_0011/README.md) | JP9 Program (unmatched) |

<a name="circuit-18"></a>
### VCC rail bypass · C13 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · VCC rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-19"></a>
### Rail selector · S1 · Select

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Rail selector · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [example_0008](../functional_block_power_supply_rail_selector/example/example_0008/README.md) | S1 Select (unmatched) |

<a name="circuit-20"></a>
### Isp · JP3 · ISP

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Isp · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0011](../functional_block_programming_isp/example/example_0011/README.md) | JP3 ISP (unmatched) |

<a name="circuit-21"></a>
### Overcurrent · F1 · 500mA-PTC

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0024](../functional_block_protection_overcurrent/example/example_0024/README.md) | F1 500mA-PTC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP9 carries UART and DTR through SJ1 and C2. J1 exposes the MCU UART side. J2 and J3 bring out analog and SPI. JP3 is ISP. S1 selects LIPO or RAW through F1. B1 spans D4 and D5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 128 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B13) | GPIO and UART | RX-IP and TX-OP reach the AVR side of R1 and R3 beside D2 to D7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Battery contacts | LIPO and ground repeat the JP1 battery connection upstream of S1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes GND, RAW |
| [J3](oomp_normalized/presentation/functional_blocks.html#B16) | SPI access | Access the synchronous serial bus · Exposes AREF, D8, D9, D10, GND, MISO, MOSI and more · connects to U1 ATMEGA328 / JP3 ISP |
| [J4](oomp_normalized/presentation/functional_blocks.html#B17) | Control and status | Use the control or status pins · Exposes GND, RESET, VCC, VIN · connects to S2 Reset / C2 0.1uF |
<!-- catalogue-blocks:end -->
