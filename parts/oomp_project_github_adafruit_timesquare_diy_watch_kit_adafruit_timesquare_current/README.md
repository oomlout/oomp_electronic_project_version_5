# Adafruit_TIMESQUARE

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

OOMP matched **0 of 17 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BATT0 | CR2032 | CR2032-THRU | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| IC1 | DS1337 | DIL08-ROUND | No supported OOMP component family could be inferred. |
| IC2 | ATMEGA168PROUND | DIL28-3-ROUND | No supported OOMP component family could be inferred. |
| LED1 | BL-M15881B | SEGMENT_BL-M15A881 | Component family was inferred, but package size was not. |
| PLUS0 | 31-XXSKINNY | B3F-31XX-SKINNIER | No supported OOMP component family could be inferred. |
| Q1 | 32.768KHz | TC38H | Component family was inferred, but package size was not. |
| R1 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R2 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R3 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R4 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R5 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R6 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R7 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R8 | 47 | 0204_7 | Component family was inferred, but package size was not. |
| R10 | 10K | 0204_7 | Component family was inferred, but package size was not. |
| SET0 | 31-XXSKINNY | B3F-31XX-SKINNIER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/TIMESQUARE-DIY-Watch-Kit)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_timesquare_diy_watch_kit_adafruit_timesquare_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [realtime_clock](../../navigation/board_pattern/realtime_clock/README.md) / [matrix](../../navigation/board_pattern/realtime_clock/matrix/README.md) / [example_0001](../board_pattern_realtime_clock_matrix/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit TIMESQUARE modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0360/README.md) · [UART](../interface_digital_uart/example/example_0188/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0120/README.md) |

[Realtime](#circuit-1) | [Led matrix](#circuit-2) | [Reset](#circuit-3) | [Microcontroller](#circuit-4) | [Coin cell](#circuit-5) | [Uart](#circuit-6) | [Switch](#circuit-7)

<a name="circuit-1"></a>
### Realtime · IC1 · DS1337

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Realtime · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1337](../../navigation/functional_block/clock/realtime/ds1337/README.md) / [example_0001](../functional_block_clock_realtime_ds1337/example/example_0001/README.md) | IC1 DS1337 (unmatched) · Q1 32.768KHz (unmatched) |

<a name="circuit-2"></a>
### Led matrix · LED1 · BL-M15881B

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Led matrix · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_matrix](../../navigation/functional_block/display/led_matrix/README.md) / [example_0005](../functional_block_display_led_matrix/example/example_0005/README.md) | LED1 BL-M15881B (unmatched) · R1 47 (unmatched) · R5 47 (unmatched) · R2 47 (unmatched) · R4 47 (unmatched) · R3 47 (unmatched) · R7 47 (unmatched) · R6 47 (unmatched) · R8 47 (unmatched) |

<a name="circuit-3"></a>
### Reset · R10 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Reset · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0038](../functional_block_programming_reset/example/example_0038/README.md) | R10 10K (unmatched) · C1 0.1uF (unmatched) |

<a name="circuit-4"></a>
### Microcontroller · IC2 · ATMEGA168PROUND

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [example_0003](../functional_block_controller_microcontroller_atmega168/example/example_0003/README.md) | IC2 ATMEGA168PROUND (unmatched) |

<a name="circuit-5"></a>
### Coin cell · BATT0 · CR2032

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · BATT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0010](../functional_block_battery_coin_cell/example/example_0010/README.md) | BATT0 CR2032 (unmatched) |

<a name="circuit-6"></a>
### Uart · FTDI0 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Uart · FTDI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0001](../functional_block_connector_uart/example/example_0001/README.md) | FTDI0 DNP (unmatched) |

<a name="circuit-7"></a>
### Switch · 2 × 31-XXSKINNY

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch · PLUS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0150](../functional_block_input_switch/example/example_0150/README.md) | PLUS0 31-XXSKINNY (unmatched) |
| [B8 · Switch · SET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=573d45&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0151](../functional_block_input_switch/example/example_0151/README.md) | SET0 31-XXSKINNY (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 clocks DS1337 via X1 and X2. The MCU crystal-capable pins instead feed anode resistors. FTDI0 is marked DNP with RXD, TXD and C1 reset coupling.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 87 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
