# Hardware/GPIO_Block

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

OOMP matched **7 of 11 eligible references (63.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |
| U4 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_GPIO_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_gpio_block_gpio_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [level_translation](../../navigation/board_pattern/interface/level_translation/README.md) / [sparkfun](../../navigation/board_pattern/interface/level_translation/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="GPIO Block modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/analog/capacitor/sparkfun/spar_4b4b51/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_4b4b51_b2](../../navigation/functional_block/analog/capacitor/sparkfun/spar_4b4b51_b2/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/configuration/strap/sparkfun/spar_4b4b51/README.md) | SJ1 GPIO Reference Select (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · UART and PWM row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/connector/header/sparkfun/spar_4b4b51/README.md) | [JP1 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B5 · GPIO row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4b4b51_b5](../../navigation/functional_block/connector/header/sparkfun/spar_4b4b51_b5/README.md) | [JP2 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B6 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B7 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_4b4b51/README.md) | U1 TXB0108 (unmatched) |
| [B9 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_4b4b51_b9](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_4b4b51_b9/README.md) | U4 TXB0108 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4b4b51/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7e0f2f](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7e0f2f/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4b51&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4b4b51](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4b4b51/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Both TXB0108s use 1.8V for VCCA and OE. SJ1 selects the common B-side reference from 3.3V or VSYS. UART1 is labelled on the A side.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 205 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | UART and PWM row | U4 translates UART1 TX/RX and RTS/CTS plus PWM0-3 labelled lines. Reference selected by SJ1. 1.8V and 3.3V exposed. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | GPIO row | U1 translates GP14/15 and GP44-49 at the SJ1 reference. Includes VSYS and ground. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B6) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. U1 and U4 translate GP and UART1 contacts. |
<!-- catalogue-blocks:end -->
