# Hardware/SparkFun_IR_Thermometer_Eval-MLX90614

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

OOMP matched **14 of 19 eligible references (73.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| S1 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MLX90614_ | TO-39 | No supported OOMP component family could be inferred. |
| U2 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | 3.3V_REG | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/IR_Thermometer_Evaluation_Board-MLX90614)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [temperature](../../navigation/board_pattern/sensor/temperature/README.md) / [infrared](../../navigation/board_pattern/sensor/temperature/infrared/README.md) / [example_0004](../board_pattern_sensor_temperature_infrared/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun IR Thermometer Eval MLX90614 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0846/README.md) · [SPI](../interface_digital_spi/example/example_0374/README.md) · [UART](../interface_digital_uart/example/example_0440/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0403/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0691/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0769/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0476/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0762/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0671/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0301/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0272/README.md) |

[Reset](#circuit-1) | [Activity](#circuit-2) | [Indicator](#circuit-3) | [Pullups · I²C](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Optical sensor](#circuit-7) | [I²C header](#circuit-8) | [UART header](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Isp](#circuit-11)

<a name="circuit-1"></a>
### Reset · S1 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0204](../functional_block_programming_reset/example/example_0204/README.md) | S1 Reset (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Activity · LED2 · green

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0870](../functional_block_indicator_activity/example/example_0870/README.md) | [LED2 green](https://oom.lt/electronic_led_0603_green) · [R4 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-3"></a>
### Indicator · LED1 · red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0332](../functional_block_indicator_status_power/example/example_0332/README.md) | [LED1 red](https://oom.lt/electronic_led_0603_red) · [R3 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-4"></a>
### Pullups · I²C · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0311](../functional_block_communication_i2c_pullups/example/example_0311/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U2 · ATMEGA328

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0038](../functional_block_controller_microcontroller_atmega328/example/example_0038/README.md) | U2 ATMEGA328 (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · U3 · 3.3V_REG

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0109](../functional_block_power_supply_linear_regulator/example/example_0109/README.md)<br>↳ Input bypass · C3 0.1uF · VCC to GND<br>↳ Input bypass · C4 10uF · VCC to GND | U3 3.3V_REG (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-7"></a>
### Optical sensor · U1 · MLX90614_

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [mlx90614](../../navigation/functional_block/sensor/optical/mlx90614/README.md) / [example_0001](../functional_block_sensor_optical_mlx90614/example/example_0001/README.md)<br>↳ Local bypass · C2 10uF · 3.3V to GND | U1 MLX90614_ (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-8"></a>
### I²C header · JP2 · 8 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2714](../functional_block_connector_header/example/example_2714/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 PORTC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-9"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0038](../functional_block_connector_uart/example/example_0038/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 FTDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-11"></a>
### Isp · J1 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Isp · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0028](../functional_block_programming_isp/example/example_0028/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 repeats MLX90614 SCL and SDA with four port C lines. JP1 takes UART and DTR reset. J1 has the separate ISP bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 89 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, PC0, PC1, PC2, PC3, SCL and more · connects to U2 ATMEGA328 / U1 MLX90614_ |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RX, TX, VCC · connects to U2 ATMEGA328 / C5 0.1uF |
<!-- catalogue-blocks:end -->
