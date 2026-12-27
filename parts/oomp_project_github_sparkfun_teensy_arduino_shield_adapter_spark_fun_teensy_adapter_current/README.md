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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [teensy](../../navigation/board_pattern/passive_adapter/teensy/README.md) / [sparkfun](../../navigation/board_pattern/passive_adapter/teensy/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Teensy Adapter modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Battery](#battery-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 5V regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_c7ef3d/README.md) | U1 5V (unmatched) · C1 10uF (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_c7ef3d/README.md) | BAT1 CoinCell (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_c7ef3d/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B4 · Signal link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [signal_link](../../navigation/functional_block/configuration/signal_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/signal_link/sparkfun/README.md) / [spar_c7ef3d_b4](../../navigation/functional_block/configuration/signal_link/sparkfun/spar_c7ef3d_b4/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B5 · Supply select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/supply_select/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/configuration/supply_select/sparkfun/spar_c7ef3d/README.md) | JP4 JUMPER-SMT_2_NO_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Teensy I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/header/sparkfun/spar_c7ef3d/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Teensy I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c7ef3d_b7](../../navigation/functional_block/connector/header/sparkfun/spar_c7ef3d_b7/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Teensy I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c7ef3d_b8](../../navigation/functional_block/connector/header/sparkfun/spar_c7ef3d_b8/README.md) | [JP7 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Teensy I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c7ef3d_b9](../../navigation/functional_block/connector/header/sparkfun/spar_c7ef3d_b9/README.md) | [JP8 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/header/arduino/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/header/arduino/sparkfun/spar_c7ef3d/README.md) | JP10 ARDUINO_R3_SHIELDUNO_R3_SHIELD_HOLES (unmatched) |
| [B11 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [sparkfun](../../navigation/functional_block/connector/header/isp/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/header/isp/sparkfun/spar_c7ef3d/README.md) | JP9 AVR_SPI_PRG_6PTH (unmatched) |
| [B12 · Teensy](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [teensy](../../navigation/functional_block/connector/header/teensy/README.md) / [sparkfun](../../navigation/functional_block/connector/header/teensy/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/header/teensy/sparkfun/spar_c7ef3d/README.md) | JP11 TEENSY-3.1SILK (unmatched) |
| [B13 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/jst/sparkfun/spar_c7ef3d/README.md) | JP3 JST2 (unmatched) |
| [B14 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7ef3d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_c7ef3d](../../navigation/functional_block/connector/power/sparkfun/spar_c7ef3d/README.md) | JP2 POWER_JACKPTH_LOCK (unmatched) |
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
