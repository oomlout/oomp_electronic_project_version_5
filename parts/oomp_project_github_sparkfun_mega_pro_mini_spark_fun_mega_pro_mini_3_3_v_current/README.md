# Hardware/SparkFun_Mega_Pro_Mini-3.3V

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

OOMP matched **21 of 39 eligible references (53.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C9, C10 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11, JP13, JP14, JP15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP18 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| J1 | ISP | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | PWMH | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP3 | ADCH | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP4 | ADCL | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP5 | XIOH1 | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP6 | XIOH2 | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP7 | COMM | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP8 | PWML | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP9 | XIOL2 | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP10 | XIOL1 | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP12 | POWER | BM08B-SRSS-TB | No supported OOMP component family could be inferred. |
| JP19 | FTDI | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA2560AU | TQFP100 | No supported OOMP component family could be inferred. |
| U2 | V_REG_3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| Y1 | RESONATORSMD | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mega_Pro_Mini)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [example_0009](../board_pattern_mcu_breakout_avr/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Mega Pro Mini 3.3 V modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0333/README.md) · [UART](../interface_digital_uart/example/example_0172/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0148/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0246/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0281/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0193/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0290/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0203/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0257/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0110/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0107/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Pullups · I²C](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Reference filter](#circuit-7) | [Resonator](#circuit-8) | [Contact](#circuit-9) | [Contact](#circuit-10) | [Power header](#circuit-11) | [Uart](#circuit-12) | [Isp](#circuit-13) | [Overcurrent](#circuit-14)

<a name="circuit-1"></a>
### Reset · S1 · SWITCH-MOMENTARY-2SMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0140](../functional_block_programming_reset/example/example_0140/README.md) | S1 SWITCH-MOMENTARY-2SMD (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · SJ1 RESET-EN (unmatched) |

<a name="circuit-2"></a>
### Indicator · LED2 · green

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0215](../functional_block_indicator_status_power/example/example_0215/README.md) | [LED2 green](https://oom.lt/electronic_led_0603_green) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-3"></a>
### Activity · LED1 · yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0532](../functional_block_indicator_activity/example/example_0532/README.md) | [LED1 yellow](https://oom.lt/electronic_led_0603_yellow) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0191](../functional_block_communication_i2c_pullups/example/example_0191/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATMEGA2560AU

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega2560](../../navigation/functional_block/controller/microcontroller/atmega2560/README.md) / [example_0001](../functional_block_controller_microcontroller_atmega2560/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 2.79 mm)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.79 mm)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 2.79 mm)<br>↳ Local bypass · C9 0.1uF · 3.3V to GND (inferred, 3.20 mm) | U1 ATMEGA2560AU (unmatched) |
| [B22 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B23 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B24 · Local bypass for U1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B25 · Local bypass for U1 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · V_REG_3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0065](../functional_block_power_supply_linear_regulator/example/example_0065/README.md)<br>↳ Input bypass · C7 10uF · VIN to GND<br>↳ Output bypass · C6 0.1uF · 3.3V to GND<br>↳ Output bypass · C8 10uF · 3.3V to GND | U2 V_REG_3.3V (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-7"></a>
### Reference filter · C2 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Reference filter · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0014](../functional_block_analog_reference_filter/example/example_0014/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-8"></a>
### Resonator · Y1 · RESONATORSMD

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0025](../functional_block_clock_resonator/example/example_0025/README.md) | Y1 RESONATORSMD (unmatched) |

<a name="circuit-9"></a>
### Contact · ADCH · ADCL + 8 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Contact · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0147](../functional_block_connector_contact/example/example_0147/README.md) | JP3 ADCH (unmatched) |
| [B10 · Contact · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0148](../functional_block_connector_contact/example/example_0148/README.md) | JP4 ADCL (unmatched) |
| [B11 · Contact · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0149](../functional_block_connector_contact/example/example_0149/README.md) | JP7 COMM (unmatched) |
| [B13 · Contact · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0151](../functional_block_connector_contact/example/example_0151/README.md) | JP12 POWER (unmatched) |
| [B14 · Contact · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0152](../functional_block_connector_contact/example/example_0152/README.md) | JP2 PWMH (unmatched) |
| [B15 · Contact · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0153](../functional_block_connector_contact/example/example_0153/README.md) | JP8 PWML (unmatched) |
| [B16 · Contact · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0154](../functional_block_connector_contact/example/example_0154/README.md) | JP5 XIOH1 (unmatched) |
| [B17 · Contact · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0155](../functional_block_connector_contact/example/example_0155/README.md) | JP6 XIOH2 (unmatched) |
| [B18 · Contact · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0156](../functional_block_connector_contact/example/example_0156/README.md) | JP10 XIOL1 (unmatched) |
| [B19 · Contact · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0157](../functional_block_connector_contact/example/example_0157/README.md) | JP9 XIOL2 (unmatched) |

<a name="circuit-10"></a>
### Contact · JP1 · 2 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0150](../functional_block_connector_contact/example/example_0150/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/2_mm/README.md) | JP1 LiPo (unmatched) |

<a name="circuit-11"></a>
### Power header · JP18 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power header · JP18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1826](../functional_block_connector_header/example/example_1826/README.md)<br>JP18 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP18 RAW](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### Uart · JP19 · FTDI

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Uart · JP19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0015](../functional_block_connector_uart/example/example_0015/README.md) | JP19 FTDI (unmatched) |

<a name="circuit-13"></a>
### Isp · J1 · ISP

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Isp · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0013](../functional_block_programming_isp/example/example_0013/README.md) | J1 ISP (unmatched) |

<a name="circuit-14"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f49e0&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0037](../functional_block_protection_overcurrent/example/example_0037/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 and JP4 split ADC8 to 15 and ADC0 to 7. JP7 carries three UARTs and I2C. JP19 takes PE0/1 with DTR reset via SJ1. J1 exposes PB1 to PB3 and reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 242 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP18](oomp_normalized/presentation/functional_blocks.html#B20) | Fused supply input | JP18 repeats JP1 ground and the source side of F1. VIN is on the opposite side. |
<!-- catalogue-blocks:end -->
