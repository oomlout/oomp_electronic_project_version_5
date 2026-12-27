# Hardware/BigTime

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_big_time_big_time_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 9 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 18 footprints. The last render placed 0 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [realtime_clock](../../navigation/board_pattern/realtime_clock/README.md) / [segment](../../navigation/board_pattern/realtime_clock/segment/README.md) / [sparkfun](../../navigation/board_pattern/realtime_clock/segment/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Big Time modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Controller](#controller-blocks) | [Display](#display-blocks) | [Battery](#battery-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/programming/reset/sparkfun/spar_e7ebc1/README.md) | R1 100k (unmatched) · C1 100nF (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ATMEGA328P_PDIP_EZ](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_e7ebc1/README.md) | U1 ATMEGA328P_PDIP_EZ (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 7-SEGMENT-4DIGIT-YOUNGSUNKIT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [segment](../../navigation/functional_block/display/segment/README.md) / [sparkfun](../../navigation/functional_block/display/segment/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/display/segment/sparkfun/spar_e7ebc1/README.md) | LED1 7-SEGMENT-4DIGIT-YOUNGSUNKIT (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_e7ebc1/README.md) | BAT0 BATTERYFOB (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/clock/crystal/sparkfun/spar_e7ebc1/README.md) | Y1 32.768kHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/connector/uart/sparkfun/spar_e7ebc1/README.md) | JP1 FTDI_BASICPTH (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/input/switch/sparkfun/spar_e7ebc1/README.md) | S1 BUTTON (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e7ebc1&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e7ebc1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e7ebc1/README.md) | C2 100nF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Y1 spans both MCU oscillator pins. JP1 carries RXI, TXO and a capacitively coupled RST path. Four digit selects and independent COL and AMPM lines drive LED1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
