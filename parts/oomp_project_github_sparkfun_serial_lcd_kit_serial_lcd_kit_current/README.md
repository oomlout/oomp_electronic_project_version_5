# hardware/Serial-LCD-Kit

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

OOMP matched **5 of 18 eligible references (27.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 22pF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C2 | 22pF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C3 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C5 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| IC1 | ATmega328-DIP-Prgrammed | DIL28-3 | No supported OOMP component family could be inferred. |
| J1 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | JST-PTH | JST-3-PTH | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | TO-92 | Component family was inferred, but package size was not. |
| R1 | 10k | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | TRIMPOT-PTH-KNOB | 3386U | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | LCD-16X2NOSILK | LCD-16X2_NOSILK | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | HC49US | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial-LCD-Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [uart](../../navigation/board_pattern/display_breakout/uart/README.md) / [example_0001](../board_pattern_display_breakout_uart/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Serial LCD Kit modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0196/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0127/README.md) |

[Crystal network](#circuit-1) | [Reset](#circuit-2) | [Panel](#circuit-3) | [Microcontroller](#circuit-4) | [Data only header](#circuit-5) | [Data only header](#circuit-6) | [UART header](#circuit-7) | [Power and data · JST](#circuit-8) | [5V rail bypass](#circuit-9) | [Debug port](#circuit-10)

<a name="circuit-1"></a>
### Crystal network · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0018](../functional_block_clock_crystal_network/example/example_0018/README.md) | Y1 16MHz (unmatched) · C1 22pF (unmatched) · C2 22pF (unmatched) |

<a name="circuit-2"></a>
### Reset · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0149](../functional_block_programming_reset/example/example_0149/README.md) | R1 10k (unmatched) · C5 0.1uF (unmatched) |

<a name="circuit-3"></a>
### Panel · U1 · LCD-16X2NOSILK

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0054](../functional_block_display_panel/example/example_0054/README.md) | U1 LCD-16X2NOSILK (unmatched) · R4 TRIMPOT-PTH-KNOB (unmatched) · Q1 2N3904 (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · IC1 · ATmega328-DIP-Prgrammed

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0020](../functional_block_controller_microcontroller_atmega328/example/example_0020/README.md) | IC1 ATmega328-DIP-Prgrammed (unmatched) |

<a name="circuit-5"></a>
### Data only header · JP2 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1932](../functional_block_connector_header/example/example_1932/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Data only header · JP7 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1933](../functional_block_connector_header/example/example_1933/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP7 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### UART header · 8 pads · 2.54 mm · 3 pads · 2.54 mm + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B7 · UART header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1934](../functional_block_connector_header/example/example_1934/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP5 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · UART header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0020](../functional_block_connector_uart/example/example_0020/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP6 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B10 · UART header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0019](../functional_block_connector_uart/example/example_0019/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-8"></a>
### Power and data · JST · JP1 · 3 pads · 2 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data · JST · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0018](../functional_block_connector_uart/example/example_0018/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power_and_data/jst/2_mm/README.md) | JP1 JST-PTH (unmatched) |

<a name="circuit-9"></a>
### 5V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 5V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1100](../functional_block_power_supply_bypass/example/example_1100/README.md) | C4 0.1uF (unmatched) |
| [B12 · 5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1101](../functional_block_power_supply_bypass/example/example_1101/README.md) | C3 10uF (unmatched) |

<a name="circuit-10"></a>
### Debug port · J1 · AVR_SPI_PRG_6PTH

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Debug port · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5abc24&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0029](../functional_block_programming_debug_port/example/example_0029/README.md) | J1 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP6 expose RX with 5V. JP4 adds TX and capacitive DTR reset, J1 accesses SPI programming. The panel uses DB4 to DB7 with DB0 to DB3 grounded.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 97 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Control and status | Use the control or status pins · Exposes RESET · connects to C5 0.1uF / IC1 ATmega328-DIP-Prgrammed |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B6) | Analog channels A0 to A5 | Access the six ATmega328 analog inputs. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | UART serial | Connect serial transmit and receive lines · Exposes 5V, D10, D11, D12, D13, GND, RX and more · connects to IC1 ATmega328-DIP-Prgrammed / J1 AVR_SPI_PRG_6PTH |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B9) | Serial display input | Connect a serial source to RX with 5V and ground. There is no TX contact on this header. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes 5V, DTR, GND, RX, TX · connects to IC1 ATmega328-DIP-Prgrammed / C5 0.1uF |
<!-- catalogue-blocks:end -->
