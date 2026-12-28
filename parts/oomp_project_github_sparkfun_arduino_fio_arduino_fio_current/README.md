# Hardware/ArduinoFio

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

OOMP matched **24 of 35 eligible references (68.6%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C6 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP6, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8, JP9 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP3 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP4 | AVR_SPI | 2X3 | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPSTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U4 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_Fio)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_fio_arduino_fio_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [xbee](../../navigation/board_pattern/mcu_breakout/xbee/README.md) / [example_0001](../board_pattern_mcu_breakout_xbee/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Arduino Fio modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0185/README.md) · [UART](../interface_digital_uart/example/example_0218/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0330/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0368/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0376/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0320/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0147/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0132/README.md) |

[Charger](#circuit-1) | [Reset](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Reference filter](#circuit-7) | [Series resistor](#circuit-8) | [Resonator](#circuit-9) | [Radio](#circuit-10) | [Power · JST](#circuit-11) | [Power header](#circuit-12) | [Data only header](#circuit-13) | [Power switch contacts header](#circuit-14) | [SPI header](#circuit-15) | [UART header](#circuit-16) | [USB](#circuit-17) | [VCC rail bypass](#circuit-18) | [USB_VIN rail bypass](#circuit-19) | [Input switch](#circuit-20) | [Isp](#circuit-21) | [Overcurrent](#circuit-22) | [Test contacts](#circuit-23)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0049](../functional_block_battery_charger_mcp73831/example/example_0049/README.md) | U1 MCP73831 (unmatched) · [R5 2K](https://oom.lt/electronic_resistor_0402_2000_ohm) |

<a name="circuit-2"></a>
### Reset · S1 · TAC_SWITCHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0154](../functional_block_programming_reset/example/example_0154/README.md) | S1 TAC_SWITCHSMD (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · SJ1 SOLDERJUMPERNC (unmatched) |

<a name="circuit-3"></a>
### Activity · 2 × Red · Green + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0589](../functional_block_indicator_activity/example/example_0589/README.md) | [D2 Green](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0590](../functional_block_indicator_activity/example/example_0590/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B5 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0591](../functional_block_indicator_activity/example/example_0591/README.md) | [D3 Red](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B6 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0592](../functional_block_indicator_activity/example/example_0592/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 470](https://oom.lt/electronic_resistor_0402_470_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U3 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0024](../functional_block_controller_microcontroller_atmega328/example/example_0024/README.md)<br>↳ Local bypass · C2 0.1uF · VCC to GND | U3 ATMEGA328 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0076](../functional_block_power_supply_linear_regulator/example/example_0076/README.md) | U2 3.3V (unmatched) |

<a name="circuit-6"></a>
### Capacitor · C10 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1155](../functional_block_analog_capacitor/example/example_1155/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-7"></a>
### Reference filter · C6 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Reference filter · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0014](../functional_block_analog_reference_filter/example/example_0014/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-8"></a>
### Series resistor · R8 · 100

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Series resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0040](../functional_block_analog_series_resistor/example/example_0040/README.md) | [R8 100](https://oom.lt/electronic_resistor_0402_100_ohm) |

<a name="circuit-9"></a>
### Resonator · Y1 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resonator · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0029](../functional_block_clock_resonator/example/example_0029/README.md) | Y1 8MHz (unmatched) |

<a name="circuit-10"></a>
### Radio · U4 · XBEE-1B3

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Radio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [example_0015](../functional_block_communication_radio/example/example_0015/README.md) | U4 XBEE-1B3 (unmatched) |

<a name="circuit-11"></a>
### Power · JST · JP3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · JST · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0056](../functional_block_connector_battery/example/example_0056/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 M02-JST-2MM-SMT (unmatched) |

<a name="circuit-12"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0057](../functional_block_connector_battery/example/example_0057/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2010](../functional_block_connector_header/example/example_2010/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-13"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2008](../functional_block_connector_header/example/example_2008/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP8 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Data only header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2009](../functional_block_connector_header/example/example_2009/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP9 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-14"></a>
### Power switch contacts header · JP7 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Power switch contacts header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2011](../functional_block_connector_header/example/example_2011/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-15"></a>
### SPI header · JP1 · 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2012](../functional_block_connector_header/example/example_2012/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 M14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-16"></a>
### UART header · JP5 · 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · UART header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2013](../functional_block_connector_header/example/example_2013/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP5 M14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-17"></a>
### USB · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B22 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0267](../functional_block_connector_usb/example/example_0267/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-18"></a>
### VCC rail bypass · C1 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-19"></a>
### USB_VIN rail bypass · C9 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · USB_VIN rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1125](../functional_block_power_supply_bypass/example/example_1125/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-20"></a>
### Input switch · S2 · SWITCH-SPSTSMD

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Input switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0027](../functional_block_power_supply_input_switch/example/example_0027/README.md) | S2 SWITCH-SPSTSMD (unmatched) |

<a name="circuit-21"></a>
### Isp · JP4 · AVR_SPI

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Isp · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0018](../functional_block_programming_isp/example/example_0018/README.md) | JP4 AVR_SPI (unmatched) |

<a name="circuit-22"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0045](../functional_block_protection_overcurrent/example/example_0045/README.md) | F1 PTCSMD (unmatched) |

<a name="circuit-23"></a>
### Test contacts · ON · RSSI

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0752](../functional_block_test_contact/example/example_0752/README.md) | TP2 ON (unmatched) |
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=683280&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0753](../functional_block_test_contact/example/example_0753/README.md) | TP1 RSSI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB X1 only carries power. JP4 provides ISP and JP5 takes analog inputs, UART and DTR. JP1 has the digital and SPI pins. SJ1 links XBee DIO3 to DTR. JP7 spans the power switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 160 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Battery access | Access the battery connections · Exposes GND, VBATT |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B16) | XBee flow control | CTS connects to the radio flow-control pin. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B17) | XBee sleep request | SLEEP_RQ reaches the radio sleep control. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B18) | USB input rail | USB_VIN and ground expose the charger input at X1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B19) | Power switch contacts | The two contacts span S2 between the fused battery and regulator input. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | SPI access | Access the synchronous serial bus · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U3 ATMEGA328 / JP4 AVR_SPI |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | UART serial | Connect serial transmit and receive lines · Exposes A0, A1, A2, A3, A4, A5, A6 and more · connects to U3 ATMEGA328 / C3 0.1uF |
<!-- catalogue-blocks:end -->
