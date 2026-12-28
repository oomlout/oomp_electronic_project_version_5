# Hardware/Arduino-Pro-Mini

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 29 footprints. The last render placed 12 component models. Check model coverage for Q1, U2, S1, LED1, C19, C13, SJ1, U1, D3, R1, R3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2, R11 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 8/16/20MHz | RESONATOR-SMD-1_1 | Component family was inferred, but package size was not. |
| R1 | RESISTOR0603-RES | 0603-RES | The component value could not be normalized into an OOMP ID. |
| R3 | RESISTOR0603-RES | 0603-RES | The component value could not be normalized into an OOMP ID. |
| S1 | Reset | TACTILE-SWITCH-SMD-ALT01 | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPERNC | SJ_2S | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_Pro_Mini_328)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [spi](../../navigation/board_pattern/mcu_breakout/spi/README.md) / [example_0001](../board_pattern_mcu_breakout_spi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun Arduino Pro Mini 328 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0164/README.md) · [UART](../interface_digital_uart/example/example_0192/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0279/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0314/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0207/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0327/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0281/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0125/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0118/README.md) |

[Microcontroller](#circuit-1) | [SPI header](#circuit-2) | [UART header](#circuit-3) | [Reset](#circuit-4) | [Resonator](#circuit-5) | [Pullups · I²C](#circuit-6) | [Linear regulator](#circuit-7) | [Rail isolation](#circuit-8) | [Red LED](#circuit-9) | [Activity](#circuit-10)

<a name="circuit-1"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/avr/atmega328/README.md) / [example_0001](../functional_block_controller_microcontroller_avr_atmega328/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND | U1 ATMEGA328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### SPI header · JP6 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SPI header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [breakout](../../navigation/functional_block/connector/header/breakout/README.md) / [example_0002](../functional_block_connector_header_breakout/example/example_0002/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) · [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) · [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) · [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-3"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart_six](../../navigation/functional_block/connector/header/uart_six/README.md) / [example_0004](../functional_block_connector_header_uart_six/example/example_0004/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-4"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [dtr](../../navigation/functional_block/programming/reset/dtr/README.md) / [example_0003](../functional_block_programming_reset_dtr/example/example_0003/README.md) | S1 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Resonator · Q1 · 8/16/20MHz

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resonator · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [three_pad](../../navigation/functional_block/clock/resonator/three_pad/README.md) / [example_0005](../functional_block_clock_resonator_three_pad/example/example_0005/README.md) | Q1 8/16/20MHz (unmatched) |

<a name="circuit-6"></a>
### Pullups · I²C · R1 · RESISTOR0603-RES

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0188](../functional_block_communication_i2c_pullups/example/example_0188/README.md) | R1 RESISTOR0603-RES (unmatched) · R3 RESISTOR0603-RES (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U2 · MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0007](../functional_block_power_supply_linear_regulator_mic5205/example/example_0007/README.md)<br>↳ Input bypass · C19 10uF · RAW to GND | U2 MIC5205 (unmatched) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-8"></a>
### Rail isolation · SJ1 · SOLDERJUMPERNC

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail isolation · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [two_pad](../../navigation/functional_block/power_supply/rail_isolation/two_pad/README.md) / [paste](../../navigation/functional_block/power_supply/rail_isolation/two_pad/paste/README.md) / [example_0001](../functional_block_power_supply_rail_isolation_two_pad_paste/example/example_0001/README.md) | SJ1 SOLDERJUMPERNC (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Red LED · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Red LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0225](../functional_block_indicator_status_power/example/example_0225/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Activity · D3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sck](../../navigation/functional_block/indicator/activity/sck/README.md) / [example_0001](../functional_block_indicator_activity_sck/example/example_0001/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 exposes analog and digital I/O. SJ1 links the MIC5205 output and red LED supply to VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 106 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify SJ1, the fitted voltage and resonator option, and the population and values of R1 and R3.
<!-- catalogue-blocks:end -->
