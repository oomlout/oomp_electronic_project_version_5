# Hardware/SparkFun_Teensy_Adapter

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

OOMP matched **4 of 12 eligible references (33.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP6, JP7 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | CoinCell | BATTCON_12MM_PTH | No supported OOMP component family could be inferred. |
| C1 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| JP2 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP3 | JST2 | JST-2-PTH | No supported OOMP component family could be inferred. |
| JP9 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP10 | ARDUINO_R3_SHIELDUNO_R3_SHIELD_HOLES | UNO_R3_SHIELD_HOLES | No supported OOMP component family could be inferred. |
| JP11 | TEENSY-3.1SILK | TEENSY-3.1 | No supported OOMP component family could be inferred. |
| U1 | 5V | TO-220-ALT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Teensy_Arduino_Shield_Adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_arduino_shield_adapter_spark_fun_teensy_adapter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [teensy](../../navigation/board_pattern/passive_adapter/teensy/README.md) / [example_0001](../board_pattern_passive_adapter_teensy/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Teensy Adapter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0814/README.md) · [SPI](../interface_digital_spi/example/example_0358/README.md) · [UART](../interface_digital_uart/example/example_0417/README.md) · [In-system programming](../interface_programming_isp/example/example_0029/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0022/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0022/README.md) · [AVR ISP](../connector_standard_programming_avr_isp/example/example_0029/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0456/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0638/README.md) |

[Linear regulator](#circuit-1) | [Coin cell](#circuit-2) | [Signal link](#circuit-3) | [Supply select](#circuit-4) | [Data only header](#circuit-5) | [Arduino shield](#circuit-6) | [ISP header](#circuit-7) | [GPIO header](#circuit-8) | [Power · JST](#circuit-9) | [Power](#circuit-10)

<a name="circuit-1"></a>
### Linear regulator · U1 · 5V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0107](../functional_block_power_supply_linear_regulator/example/example_0107/README.md)<br>↳ Input bypass · C1 10uF · VRAW to GND | U1 5V (unmatched) · C1 10uF (unmatched) |

<a name="circuit-2"></a>
### Coin cell · BAT1 · CoinCell

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0036](../functional_block_battery_coin_cell/example/example_0036/README.md) | BAT1 CoinCell (unmatched) |

<a name="circuit-3"></a>
### Signal link · 2 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Signal link · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0034](../functional_block_configuration_signal_link/example/example_0034/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B4 · Signal link · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [example_0035](../functional_block_configuration_signal_link/example/example_0035/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

<a name="circuit-4"></a>
### Supply select · JP4 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Supply select · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0026](../functional_block_configuration_supply_select/example/example_0026/README.md) | JP4 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-5"></a>
### Data only header · 3 × 2 pads · 2.54 mm · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2663](../functional_block_connector_header/example/example_2663/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2664](../functional_block_connector_header/example/example_2664/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2665](../functional_block_connector_header/example/example_2665/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2666](../functional_block_connector_header/example/example_2666/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP8 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Arduino shield · JP10 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Arduino shield · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [example_0029](../functional_block_connector_header_arduino/example/example_0029/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | JP10 ARDUINO_R3_SHIELDUNO_R3_SHIELD_HOLES (unmatched) |

<a name="circuit-7"></a>
### ISP header · JP9 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · ISP header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [example_0011](../functional_block_connector_header_isp/example/example_0011/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | JP9 AVR_SPI_PRG_6PTH (unmatched) |

<a name="circuit-8"></a>
### GPIO header · JP11 · 37 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [teensy](../../navigation/functional_block/connector/header/teensy/README.md) / [example_0003](../functional_block_connector_header_teensy/example/example_0003/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | JP11 TEENSY-3.1SILK (unmatched) |

<a name="circuit-9"></a>
### Power · JST · JP3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Power · JST · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0120](../functional_block_connector_jst/example/example_0120/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP3 JST2 (unmatched) |

<a name="circuit-10"></a>
### Power · JP2 · POWER_JACKPTH_LOCK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Power · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0031](../functional_block_connector_power/example/example_0031/README.md) | JP2 POWER_JACKPTH_LOCK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ1 selects A4 or A6 for SDA. SJ2 selects A5 or A7 for SCL. JP4 may supply the ISP port. Coin cell serves RTC_BATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Teensy I/O | AREF and ground reach JP11. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B7) | Teensy I/O | A8 and A9 reach JP11. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Teensy I/O | A10 and A11 reach JP11. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B9) | Teensy I/O | A14/DAC and PROG reach JP11. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | ISP header | MISO, MOSI, SCK and RESET share the host. Check JP4 before powering. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B12) | Teensy bus | SPI and RX/TX pass between hosts. Check SDA/SCL jumpers. Analog and GPIO contacts fan out. |
<!-- catalogue-blocks:end -->
