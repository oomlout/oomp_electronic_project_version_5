# Hardware/BigTime

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_big_time_big_time_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **0 of 9 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 18 footprints. The last render placed 0 component models. Check model coverage for LED1, C2, BAT0, C1, S1, U1, Y1, JP1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | BATTERYFOB | BATTERY_20MM_PTH_COMPACT | No supported OOMP component family could be inferred. |
| C1 | 100nF | CAP-PTH-SMALLEZ | Component family was inferred, but package size was not. |
| C2 | 100nF | CAP-PTH-SMALLEZ | Component family was inferred, but package size was not. |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| LED1 | 7-SEGMENT-4DIGIT-YOUNGSUNKIT | 7-SEGMENT-4DIGIT-YOUNGSUN-KIT | Component family was inferred, but package size was not. |
| R1 | 100k | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | BUTTON | TACTILE-PTH-SIDEEZ | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P_PDIP_EZ | DIL28-EZ | No supported OOMP component family could be inferred. |
| Y1 | 32.768kHz | TC26HEZ | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BigTime)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_big_time_big_time_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [clock_display](../../navigation/board_pattern/clock/clock_display/README.md) / [example_0002](../board_pattern_clock_clock_display/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Big Time modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0474/README.md) |
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0328/README.md) |

[Reset](#circuit-1) | [Microcontroller](#circuit-2) | [Segment](#circuit-3) | [Coin cell](#circuit-4) | [Crystal](#circuit-5) | [Uart](#circuit-6) | [Switch](#circuit-7) | [VCC rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Reset · R1 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0212](../functional_block_programming_reset/example/example_0212/README.md) | R1 100k (unmatched) · C1 100nF (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U1 · ATMEGA328P_PDIP_EZ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0042](../functional_block_controller_microcontroller_atmega328/example/example_0042/README.md) | U1 ATMEGA328P_PDIP_EZ (unmatched) |

<a name="circuit-3"></a>
### Segment · LED1 · 7-SEGMENT-4DIGIT-YOUNGSUNKIT

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Segment · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [example_0014](../functional_block_display_segment/example/example_0014/README.md) | LED1 7-SEGMENT-4DIGIT-YOUNGSUNKIT (unmatched) |

<a name="circuit-4"></a>
### Coin cell · BAT0 · BATTERYFOB

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Coin cell · BAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0039](../functional_block_battery_coin_cell/example/example_0039/README.md) | BAT0 BATTERYFOB (unmatched) |

<a name="circuit-5"></a>
### Crystal · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0188](../functional_block_clock_crystal/example/example_0188/README.md) | Y1 32.768kHz (unmatched) |

<a name="circuit-6"></a>
### Uart · JP1 · FTDI_BASICPTH

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Uart · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0040](../functional_block_connector_uart/example/example_0040/README.md) | JP1 FTDI_BASICPTH (unmatched) |

<a name="circuit-7"></a>
### Switch · S1 · BUTTON

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0708](../functional_block_input_switch/example/example_0708/README.md) | S1 BUTTON (unmatched) |

<a name="circuit-8"></a>
### VCC rail bypass · C2 · 100nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1383](../functional_block_power_supply_bypass/example/example_1383/README.md) | C2 100nF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 spans both MCU oscillator pins. JP1 carries RXI, TXO and a capacitively coupled RST path. Four digit selects and independent COL and AMPM lines drive LED1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
