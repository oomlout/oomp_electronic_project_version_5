# Hardware/v13/SparkFun_Pro_Micro

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 33 footprints. The last render placed 18 component models. Check model coverage for D2, X1, C19, Y1, SJ1, C13, F1, U2, U3.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C4 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C10 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| F1 | 500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| SJ1 | Closed for 5V Board | SJ_2S | No supported OOMP component family could be inferred. |
| U2 | MIC5219 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA32U4 | QFN-44-NOPAD_1_1-OUTFAKES | No supported OOMP component family could be inferred. |
| X1 | USB-ABIN&OUT | USB-AB-MICRO-SMD-V03-IN&OUT | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pro_Micro)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [example_0019](../board_pattern_mcu_breakout_avr/example/example_0019/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Pro Micro modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0267/README.md) · [UART](../interface_digital_uart/example/example_0324/README.md) · [USB data](../interface_digital_usb/example/example_0220/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0501/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0561/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0371/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0485/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0215/README.md) |

[Crystal](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Reference filter](#circuit-8) | [USB](#circuit-9) | [Strap](#circuit-10) | [SPI header](#circuit-11) | [UART header](#circuit-12) | [USB](#circuit-13) | [UVCC rail bypass](#circuit-14) | [Reset bias](#circuit-15) | [Overcurrent](#circuit-16)

<a name="circuit-1"></a>
### Crystal · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0150](../functional_block_clock_crystal/example/example_0150/README.md) | Y1 16MHz (unmatched) · [C2 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C4 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-2"></a>
### Activity · Green · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0746](../functional_block_indicator_activity/example/example_0746/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0747](../functional_block_indicator_activity/example/example_0747/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R4 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0289](../functional_block_indicator_status_power/example/example_0289/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U3 · ATMEGA32U4

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32](../../navigation/functional_block/controller/microcontroller/atmega32/README.md) / [example_0008](../functional_block_controller_microcontroller_atmega32/example/example_0008/README.md) | U3 ATMEGA32U4 (unmatched) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Linear regulator · U2 · MIC5219

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [example_0013](../functional_block_power_supply_linear_regulator_mic5219/example/example_0013/README.md)<br>↳ Output bypass · C13 10uF · VCC to GND | U2 MIC5219 (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-6"></a>
### Capacitor · 0.1uF · 10uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1418](../functional_block_analog_capacitor/example/example_1418/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1701](../functional_block_analog_capacitor/example/example_1701/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B9 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1232](../functional_block_analog_capacitor/example/example_1232/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-7"></a>
### Diode · D2 · DIODESOD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0498](../functional_block_analog_diode/example/example_0498/README.md) | D2 DIODESOD (unmatched) |

<a name="circuit-8"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0019](../functional_block_analog_reference_filter/example/example_0019/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### USB · 2 × 22

| Circuit and taxonomy | Components |
|---|---|
| [B12 · USB · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0029](../functional_block_communication_usb_series_resistor/example/example_0029/README.md) | [R5 22](https://oom.lt/electronic_resistor_0603_22_ohm) |
| [B13 · USB · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series_resistor](../../navigation/functional_block/communication/usb/series_resistor/README.md) / [example_0030](../functional_block_communication_usb_series_resistor/example/example_0030/README.md) | [R7 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-10"></a>
### Strap · SJ1 · Closed for 5V Board

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0844](../functional_block_configuration_strap/example/example_0844/README.md) | SJ1 Closed for 5V Board (unmatched) |

<a name="circuit-11"></a>
### SPI header · JP6 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · SPI header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2227](../functional_block_connector_header/example/example_2227/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-12"></a>
### UART header · JP7 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · UART header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2426](../functional_block_connector_header/example/example_2426/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-13"></a>
### USB · X1 · USB-ABIN&amp;OUT

| Circuit and taxonomy | Components |
|---|---|
| [B17 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0306](../functional_block_connector_usb/example/example_0306/README.md) | X1 USB-ABIN&amp;OUT (unmatched) |

<a name="circuit-14"></a>
### UVCC rail bypass · C6 · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · UVCC rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1237](../functional_block_power_supply_bypass/example/example_1237/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-15"></a>
### Reset bias · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0138](../functional_block_programming_reset_bias/example/example_0138/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-16"></a>
### Overcurrent · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b1a52&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0062](../functional_block_protection_overcurrent/example/example_0062/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP6 exposes analog inputs, SPI and reset while JP7 carries digital lines and UART. F1 feeds D2 toward RAW. SJ1 links the fused input to VCC. D1 is driven by D14.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 122 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP6](oomp_normalized/presentation/functional_blocks.html#B15) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U3 ATMEGA32U4 / R2 10K |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B16) | UART serial | Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U3 ATMEGA32U4 |
<!-- catalogue-blocks:end -->
