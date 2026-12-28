# hardware/RaspiRobot_Board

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

OOMP matched **6 of 26 eligible references (23.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3, JP4, JP5, JP6 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7, JP8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C2 | 220uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| IC1 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | LM2940CT-5.0 | TO220-IGO | No supported OOMP component family could be inferred. |
| IC3 | 7406N | DIL14 | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP1 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP2 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP9 | M13X22X13 | 2X13 | No supported OOMP component family could be inferred. |
| LED1 | green | LED3MM | Component family was inferred, but package size was not. |
| LED2 | yellow | LED3MM | Component family was inferred, but package size was not. |
| R1 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R2 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R3 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R4 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R5 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R6 | 470 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R7 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R8 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RaspiRobot)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [example_0001](../board_pattern_driver/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Raspi Robot Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0035/README.md) · [UART](../interface_digital_uart/example/example_0017/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0024/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0030/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0020/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0022/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0028/README.md) |

[Linear regulator](#circuit-1) | [Motor](#circuit-2) | [Uart](#circuit-3) | [Activity](#circuit-4) | [Rail bias](#circuit-5) | [I²C header](#circuit-6) | [Power and data header](#circuit-7) | [Robot host header](#circuit-8) | [Switch 1 header](#circuit-9) | [Power](#circuit-10) | [Terminal](#circuit-11) | [Inverter](#circuit-12)

<a name="circuit-1"></a>
### Linear regulator · IC2 · LM2940CT-5.0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm2940](../../navigation/functional_block/power_supply/linear_regulator/lm2940/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_lm2940/example/example_0001/README.md)<br>↳ Input bypass · C2 220uF · VIN to GND<br>↳ Output bypass · C1 100uF · VCC to GND<br>↳ Output bypass · C3 0.1uF · VCC to GND | IC2 LM2940CT-5.0 (unmatched) · C2 220uF (unmatched) · C1 100uF (unmatched) · C3 0.1uF (unmatched) |

<a name="circuit-2"></a>
### Motor · IC1 · L293D

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [example_0005](../functional_block_drive_motor_l293/example/example_0005/README.md) | IC1 L293D (unmatched) · R7 1k (unmatched) · R8 1k (unmatched) |

<a name="circuit-3"></a>
### Uart · JP8 · UART

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Uart · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [example_0001](../functional_block_communication_uart/example/example_0001/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP8 UART](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) · R5 270 (unmatched) · R6 470 (unmatched) |

<a name="circuit-4"></a>
### Activity · green · yellow

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0366](../functional_block_indicator_activity/example/example_0366/README.md) | LED1 green (unmatched) · R1 270 (unmatched) |
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0367](../functional_block_indicator_activity/example/example_0367/README.md) | LED2 yellow (unmatched) · R2 270 (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 2 × 1k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0873](../functional_block_analog_rail_bias/example/example_0873/README.md) | R3 1k (unmatched) |
| [B7 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0874](../functional_block_analog_rail_bias/example/example_0874/README.md) | R4 1k (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP7 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1358](../functional_block_connector_header/example/example_1358/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP7 I2C](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### Power and data header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1363](../functional_block_connector_header/example/example_1363/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Power and data header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1359](../functional_block_connector_header/example/example_1359/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### Robot host header · JP9 · 2 × 13 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Robot host header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1360](../functional_block_connector_header/example/example_1360/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/unclassified/header/2_54_mm/dual_row/README.md) | JP9 M13X22X13 (unmatched) |

<a name="circuit-9"></a>
### Switch 1 header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Switch 1 header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1361](../functional_block_connector_header/example/example_1361/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 SW1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Switch 2 header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1362](../functional_block_connector_header/example/example_1362/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 SW2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-10"></a>
### Power · J1 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0018](../functional_block_connector_power/example/example_0018/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |

<a name="circuit-11"></a>
### Terminal · 2 × M023.5MM_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0157](../functional_block_connector_terminal/example/example_0157/README.md) | JP1 M023.5MM_LOCK (unmatched) |
| [B16 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0158](../functional_block_connector_terminal/example/example_0158/README.md) | JP2 M023.5MM_LOCK (unmatched) |

<a name="circuit-12"></a>
### Inverter · IC3 · 7406N

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Inverter · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [7406](../../navigation/functional_block/logic/inverter/7406/README.md) / [example_0001](../functional_block_logic_inverter_7406/example/example_0001/README.md) | IC3 7406N (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC3 request gate P maps GND and VCC to 7 and 14. IC1 logic uses VCC and motor stage VIN. R5 links JP8.2 to RX, with R6 to ground at JP8.2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 108 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B3) | Host serial | TX reaches JP9 directly. Pin 2 reaches RX via 270 ohms and GND via 470 ohms. Pin 3 is VCC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Host I²C | SDA and SCL reach JP9 pins 3 and 5. Pins 1 and 4 are 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Inverter output 1 | IC3 gate C output reaches pin 1. Pin 2 carries VCC. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Inverter output 2 | IC3 gate D output reaches pin 1. Pin 2 carries VCC. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | Robot host | SDA/SCL, TX/RX, switch and LED lines, C/D, bridge enables and 1A/3A reach the host. VCC differs from 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Switch 1 | SW1 reaches JP9 and a 1k pull to 3.3V via R3. Pin 1 is ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Switch 2 | SW2 reaches JP9 and a 1k pull to 3.3V via R4. Pin 1 is ground. |
<!-- catalogue-blocks:end -->
