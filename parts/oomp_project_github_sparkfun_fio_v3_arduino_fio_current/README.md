# Hardware/Arduino-Fio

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

OOMP matched **39 of 52 eligible references (75.0%)**. Those matches cover 19 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 66 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4, C14 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C7 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C11, C12 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D4, D5 | 3 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, LED1 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP16, JP17 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7, JP14 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8, JP9 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R7, R10, R13 | 6 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | Need 16 V, 10% and tantalum evidence beyond case size and capacitance. |
| C13 | 10uF | EIA3216 | Need 16 V, 10% and tantalum evidence beyond case size and capacitance. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP3 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP4 | AVR_SPI | 2X3 | No supported OOMP component family could be inferred. |
| S2 | Power Switch | AYZ0202 | missing schematic pins |
| S3 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | XBEE | XBEE-SMD | No supported OOMP component family could be inferred. |
| U5 | ATmega32U4 | QFN-44-NOPAD_1_1 | No supported OOMP component family could be inferred. |
| U6 | MIC5219-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| X2 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | No supported OOMP component family could be inferred. |
| Y2 | 8MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Fio_v3)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_fio_v3_arduino_fio_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0035](../board_pattern_mcu_avr/example/example_0035/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Arduino Fio modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0231/README.md) · [UART](../interface_digital_uart/example/example_0278/README.md) · [USB data](../interface_digital_usb/example/example_0188/README.md) · [In-system programming](../interface_programming_isp/example/example_0020/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0420/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0469/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0475/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0315/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0408/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0192/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0167/README.md) |

[Crystal](#circuit-1) | [Charger](#circuit-2) | [Divider](#circuit-3) | [Activity](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Capacitor](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Strap](#circuit-11) | [Power · JST](#circuit-12) | [Power header](#circuit-13) | [External switch header](#circuit-14) | [Data only header](#circuit-15) | [GPIO header](#circuit-16) | [USB](#circuit-17) | [UART header](#circuit-18) | [Switch](#circuit-19) | [Debug port](#circuit-20) | [Reset](#circuit-21) | [Overcurrent](#circuit-22) | [Test contacts](#circuit-23)

<a name="circuit-1"></a>
### Crystal · Y2 · 8MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0137](../functional_block_clock_crystal/example/example_0137/README.md) | Y2 8MHz (unmatched) · [C5 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C7 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-2"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0056](../functional_block_battery_charger_mcp73831/example/example_0056/README.md)<br>↳ Local bypass · C1 10uF · VBATT to GND | U1 MCP73831 (unmatched) · [R5 2K](https://oom.lt/electronic_resistor_0603_2000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) (candidate) · [C9 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-3"></a>
### Divider · R14 · 1k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Divider · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [divider](../../navigation/functional_block/analog/divider/README.md) / [example_0001](../functional_block_analog_divider/example/example_0001/README.md) | [R14 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R15 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Activity · 3 × Yellow · Blue + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0672](../functional_block_indicator_activity/example/example_0672/README.md) | [D6 Blue](https://oom.lt/electronic_led_0603_blue) · [R10 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0674](../functional_block_indicator_activity/example/example_0674/README.md) | [D2 Green](https://oom.lt/electronic_led_0603_green) · [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0675](../functional_block_indicator_activity/example/example_0675/README.md) | [D3 Red](https://oom.lt/electronic_led_0603_red) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B8 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0676](../functional_block_indicator_activity/example/example_0676/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B9 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0677](../functional_block_indicator_activity/example/example_0677/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 470](https://oom.lt/electronic_resistor_0603_470_ohm) |
| [B10 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0673](../functional_block_indicator_activity/example/example_0673/README.md) | [D5 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-5"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0270](../functional_block_indicator_status_power/example/example_0270/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R13 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-6"></a>
### Microcontroller · U5 · ATmega32U4

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Microcontroller · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [example_0011](../functional_block_controller_microcontroller_atmega32u4/example/example_0011/README.md) | U5 ATmega32U4 (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U6 · MIC5219-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Linear regulator · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521933](../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_mic521933/example/example_0003/README.md)<br>↳ Output bypass · C13 10uF · 3.3V to GND | U6 MIC5219-3.3 (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) (candidate) |

<a name="circuit-8"></a>
### Capacitor · 3 × 1uF · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1271](../functional_block_analog_capacitor/example/example_1271/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1456](../functional_block_analog_capacitor/example/example_1456/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B15 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1272](../functional_block_analog_capacitor/example/example_1272/README.md) | [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B16 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1005](../functional_block_analog_capacitor/example/example_1005/README.md) | [C12 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B17 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1273](../functional_block_analog_capacitor/example/example_1273/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Rail bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1506](../functional_block_analog_rail_bias/example/example_1506/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Resistor · 2 × 22 · 100

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0898](../functional_block_analog_resistor/example/example_0898/README.md) | [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B20 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0899](../functional_block_analog_resistor/example/example_0899/README.md) | [R11 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B21 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0900](../functional_block_analog_resistor/example/example_0900/README.md) | [R12 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-11"></a>
### Strap · SOLDERJUMPERNC · USB Power

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0791](../functional_block_configuration_strap/example/example_0791/README.md) | SJ1 SOLDERJUMPERNC (unmatched) |
| [B23 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0792](../functional_block_configuration_strap/example/example_0792/README.md) | SJ2 USB Power (unmatched) |

<a name="circuit-12"></a>
### Power · JST · JP3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Power · JST · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0056](../functional_block_connector_battery/example/example_0056/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 M02-JST-2MM-SMT (unmatched) |

<a name="circuit-13"></a>
### Power header · 2 × 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Power header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2202](../functional_block_connector_header/example/example_2202/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP6 External Charge](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B26 · Power header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2203](../functional_block_connector_header/example/example_2203/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP14 External Power](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-14"></a>
### External switch header · JP7 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B27 · External switch header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2204](../functional_block_connector_header/example/example_2204/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP7 External Switch](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-15"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2008](../functional_block_connector_header/example/example_2008/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP8 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B29 · Data only header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2009](../functional_block_connector_header/example/example_2009/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP9 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-16"></a>
### GPIO header · 2 × 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B30 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2205](../functional_block_connector_header/example/example_2205/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 M14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |
| [B31 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2206](../functional_block_connector_header/example/example_2206/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 M14](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_14_pin) |

<a name="circuit-17"></a>
### USB · X2 · USB_MICROB_PLUGCONN-11752

| Circuit and taxonomy | Components |
|---|---|
| [B32 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0289](../functional_block_connector_usb/example/example_0289/README.md) | X2 USB_MICROB_PLUGCONN-11752 (unmatched) |

<a name="circuit-18"></a>
### UART header · U4 · 20 pads

| Circuit and taxonomy | Components |
|---|---|
| [B33 · UART header · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [example_0006](../functional_block_connector_xbee/example/example_0006/README.md)<br>U4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) | U4 XBEE (unmatched) |

<a name="circuit-19"></a>
### Switch · S2 · Power Switch

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [example_0007](../functional_block_power_supply_switch/example/example_0007/README.md) | [S2 Power Switch](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-20"></a>
### Debug port · JP4 · AVR_SPI

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Debug port · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0036](../functional_block_programming_debug_port/example/example_0036/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP4 AVR_SPI (unmatched) |

<a name="circuit-21"></a>
### Reset · S3 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Reset · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0130](../functional_block_programming_reset/example/example_0130/README.md) | S3 Reset (unmatched) |

<a name="circuit-22"></a>
### Overcurrent · F1 · PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0051](../functional_block_protection_overcurrent/example/example_0051/README.md) | F1 PTCSMD (unmatched) |

<a name="circuit-23"></a>
### Test contacts · ON · RSSI

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0820](../functional_block_test_contact/example/example_0820/README.md) | TP2 ON (unmatched) |
| [B39 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82f4ff&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0821](../functional_block_test_contact/example/example_0821/README.md) | TP1 RSSI (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ATmega32U4 U5 uses the 8 MHz Y2 network. JP1 has SCK and JP2 has MISO and MOSI. D2/D3 are labelled digital, without a wired I2C peer. JP7 parallels the power switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

39 blocks · 200 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B25) | External charge | USB_VCC reaches charger U1 and X2, plus ground. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B26) | External power | VBATT and ground shared with JP3 and U1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B27) | External switch | Connects across S2 from the F1 side of VBATT to RAW. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B28) | XBee CTS | Single contact for U4 CTS. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B29) | Sleep request | Single contact for U4 SLEEP_RQ. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B30) | Digital row | U5 D2-11, D17 and SCK with 3.3V and ground. SCK joins JP4. Remaining SPI lines reach JP2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Analog and serial | Access A0-5, AREF, RXI/TXO, reset and MISO/MOSI at U5. SCK is on JP1. Also 3.3V and ground. |
| [U4](oomp_normalized/presentation/functional_blocks.html#B33) | XBee socket | U5 TXO feeds DIN via R8 and DOUT reaches RXI. CTS and SLEEP_RQ reach JP8/9. SJ1 links DIO3 and DTR. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B35) | AVR programming | MISO, MOSI and SCK plus reset, 3.3V and ground reach ATmega32U4 U5 for in-system programming. |
<!-- catalogue-blocks:end -->
