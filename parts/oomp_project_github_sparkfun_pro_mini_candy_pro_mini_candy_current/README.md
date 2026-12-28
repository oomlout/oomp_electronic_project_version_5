# Hardware/Pro-Mini-Candy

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

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R11 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 8/16/20MHz | RESONATOR-SMD | Component family was inferred, but package size was not. |
| R1 | RESISTOR0402-RES | 0402-RES | The component value could not be normalized into an OOMP ID. |
| R3 | RESISTOR0402-RES | 0402-RES | The component value could not be normalized into an OOMP ID. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Pro_Mini_Candy)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_pro_mini_candy_pro_mini_candy_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [example_0016](../board_pattern_mcu_breakout_avr/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pro Mini Candy modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0241/README.md) · [UART](../interface_digital_uart/example/example_0287/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0433/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0482/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0487/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0325/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0420/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0196/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0172/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Reset](#circuit-1) | [Pullups · I²C](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Reference filter](#circuit-8) | [Resonator](#circuit-9) | [Data only header](#circuit-10) | [I²C header](#circuit-11) | [SPI header](#circuit-12) | [UART header](#circuit-13)

<a name="circuit-1"></a>
### Reset · S2 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0171](../functional_block_programming_reset/example/example_0171/README.md) | S2 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · RESISTOR0402-RES

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0233](../functional_block_communication_i2c_pullups/example/example_0233/README.md) | R1 RESISTOR0402-RES (unmatched) · R3 RESISTOR0402-RES (unmatched) |

<a name="circuit-3"></a>
### Activity · D3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0681](../functional_block_indicator_activity/example/example_0681/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-4"></a>
### Indicator · LED1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0273](../functional_block_indicator_status_power/example/example_0273/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0031](../functional_block_controller_microcontroller_atmega328/example/example_0031/README.md)<br>↳ Local bypass · C10 0.1uF · VCC to GND (inferred, 1.88 mm)<br>↳ Local bypass · C3 0.1uF · VCC to GND | U1 ATMEGA328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Local bypass for U1 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · MIC5205

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0012](../functional_block_power_supply_linear_regulator_mic5205/example/example_0012/README.md)<br>↳ Output bypass · C13 10uF · VCC to GND | U2 MIC5205 (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · C19 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1701](../functional_block_analog_capacitor/example/example_1701/README.md) | [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-8"></a>
### Reference filter · C1 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Reference filter · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [example_0010](../functional_block_analog_reference_filter/example/example_0010/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Resonator · Q1 · 8/16/20MHz

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Resonator · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0031](../functional_block_clock_resonator/example/example_0031/README.md) | Q1 8/16/20MHz (unmatched) |

<a name="circuit-10"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2224](../functional_block_connector_header/example/example_2224/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2225](../functional_block_connector_header/example/example_2225/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### I²C header · JP2 · 2 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2226](../functional_block_connector_header/example/example_2226/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-12"></a>
### SPI header · JP6 · 12 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · SPI header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2227](../functional_block_connector_header/example/example_2227/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

<a name="circuit-13"></a>
### UART header · 12 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · UART header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2228](../functional_block_connector_header/example/example_2228/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B15 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8682bf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0026](../functional_block_connector_uart/example/example_0026/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes UART and DTR. JP6 carries SPI, JP7 repeats UART and reset. JP2 reaches A4 and A5 with VCC bias, JP3 and JP4 reach A6 and A7. Q1 lists multiple frequencies.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B10) | A6 analog access | A6 reaches the corresponding AVR analog channel. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | A7 analog access | A7 reaches the corresponding AVR analog channel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | A4 and A5 | These two analog pins also support the I2C pair. Both have a resistor to VCC. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / S2 Reset |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B14) | UART serial | Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / S2 Reset |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B15) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RXI, TXO, VCC · connects to U1 ATMEGA328 / C2 0.1uF |
<!-- catalogue-blocks:end -->
