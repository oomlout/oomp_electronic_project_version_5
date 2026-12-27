# Hardware/Qwiic-OpenLog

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

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICRO-SD | MICRO-SD-SOCKET | No supported OOMP component family could be inferred. |
| J2 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | SMD | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| Q1 | 16MHZ | RESONATOR-SMD | Component family was inferred, but package size was not. |
| U2 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_OpenLog)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_open_log_qwiic_open_log_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [i2c](../../navigation/board_pattern/data_logger/i2c/README.md) / [sparkfun](../../navigation/board_pattern/data_logger/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Qwiic Open Log modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Connector](#connector-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/programming/reset/sparkfun/spar_eb0a75/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_5f6f15](../../navigation/functional_block/programming/isp/sparkfun/spar_5f6f15/README.md) | J5 ISP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_eb0a75/README.md) | J2 SMD (unmatched) · J4 SMD (unmatched) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/connector/uart/sparkfun/spar_eb0a75/README.md) | [J6 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_877a76](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_877a76/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_5f6f15_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_5f6f15_b4/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/indicator/activity/sparkfun/spar_eb0a75/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_eb0a75/README.md) | U2 ATMEGA328P (unmatched) · [C1 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/clock/resonator/sparkfun/spar_eb0a75/README.md) | Q1 16MHZ (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Chip select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/chip_select/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/configuration/chip_select/sparkfun/spar_eb0a75/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/configuration/address/sparkfun/spar_eb0a75/README.md) | ADR0 SOLDERJUMPERNO (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_eb0a75](../../navigation/functional_block/memory/removable/sparkfun/spar_eb0a75/README.md) | J1 MICRO-SD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0a75&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_12e84b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_12e84b/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2, J3 and J4 expose I2C. J6 takes serial and DTR. J5 exposes ISP signals shared with the SD socket. R3 biases card select. ADR0 grounds ADDR when closed.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 95 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J2 SMD / J4 SMD |
| [J6](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, DTR, GND, RXI, TXO · connects to U2 ATMEGA328P / C2 0.1uF |
<!-- catalogue-blocks:end -->
