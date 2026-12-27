# Hardware/Console_Block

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

OOMP matched **23 of 30 eligible references (76.7%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C9 | 3 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R10 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0603_120000_ohm`](https://oom.lt/electronic_resistor_0603_120000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E1 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| JP1 | USB_MICROB | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| L1 | 1.0uH | INDUCTOR-SRP4020 | Component family was inferred, but package size was not. |
| S1 | POWER | TACTILE_SWITCH-SMD-RIGHT-ANGLE | No supported OOMP component family could be inferred. |
| U2 | FT231XS-U | SSOP20_L | No supported OOMP component family could be inferred. |
| U4 | TPS62065 | WSON-8-PAD | No supported OOMP component family could be inferred. |
| U$3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_Console_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_console_block_console_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [sparkfun](../../navigation/board_pattern/interface/usb_uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Console Block modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Input](#input-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TPS62065 buck](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [tps62065](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/README.md) / [spar_82a277](../../navigation/functional_block/power_supply/switching_converter/buck/tps62065/sparkfun/spar_82a277/README.md) | U4 TPS62065 (unmatched) · L1 1.0uH (unmatched) · [R13 680k](https://oom.lt/electronic_resistor_0603_680000_ohm) · [R14 120k](https://oom.lt/electronic_resistor_0603_120000_ohm) · [C9 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C8 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C10 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B2 · DCIN path](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switch](../../navigation/functional_block/power_supply/switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switch/sparkfun/README.md) / [spar_82a277](../../navigation/functional_block/power_supply/switch/sparkfun/spar_82a277/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power button](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_754d32](../../navigation/functional_block/input/switch/sparkfun/spar_754d32/README.md) | S1 POWER (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · FT231XS-U console](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231x](../../navigation/functional_block/communication/usb_uart/ft231x/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft231x/sparkfun/README.md) / [spar_82a277](../../navigation/functional_block/communication/usb_uart/ft231x/sparkfun/spar_82a277/README.md) | U2 FT231XS-U (unmatched) · [R1 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [R2 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C3 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [C4 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [R6 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R7 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_754d32](../../navigation/functional_block/indicator/activity/sparkfun/spar_754d32/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_82a277](../../navigation/functional_block/indicator/activity/sparkfun/spar_82a277/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ1 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_82a277_b7](../../navigation/functional_block/indicator/activity/sparkfun/spar_82a277_b7/README.md) | [D2 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ2 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U$3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B9 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | E1 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a277&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_82a277](../../navigation/functional_block/connector/usb/sparkfun/spar_82a277/README.md) | JP1 USB_MICROB (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

FT231XS-U TXD reaches GP134 RX through R6 and RXD reaches GP135 TX through R7. CBUS1/2 drive optional LED paths. VCCIO uses 1.8V.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 226 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$3](oomp_normalized/presentation/functional_blocks.html#B8) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. UART2 reaches U2 through R6 and R7. |
<!-- catalogue-blocks:end -->
