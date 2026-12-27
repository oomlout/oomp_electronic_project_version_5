# Hardware/Dual_H-Bridge_Block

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_680_ohm`](https://oom.lt/electronic_resistor_0603_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| U1 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |
| U2 | EDISON_CONNECTOR_FULLMOUNTING_HOLES | EDISON_DAUGHTER | No supported OOMP component family could be inferred. |
| U3 | EDISON_CONNECTOR_FULLHEADER | DF40C-70DP-0.4(51) | No supported OOMP component family could be inferred. |
| U4 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Edison_H-Bridge_Block)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_edison_h_bridge_block_dual_h_bridge_block_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [motor](../../navigation/board_pattern/driver/motor/README.md) / [sparkfun](../../navigation/board_pattern/driver/motor/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Dual H Bridge Block modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · TB6612FNG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/tb6612/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/drive/motor/tb6612/sparkfun/spar_168772/README.md) | U1 TB6612FNG (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motor A indication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [bidirectional](../../navigation/functional_block/indicator/bidirectional/README.md) / [sparkfun](../../navigation/functional_block/indicator/bidirectional/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/indicator/bidirectional/sparkfun/spar_168772/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [D5 RED](https://oom.lt/electronic_led_0603_red) · [R1 680](https://oom.lt/electronic_resistor_0603_680_ohm) |
| [B3 · Motor B indication](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [bidirectional](../../navigation/functional_block/indicator/bidirectional/README.md) / [sparkfun](../../navigation/functional_block/indicator/bidirectional/sparkfun/README.md) / [spar_168772_b3](../../navigation/functional_block/indicator/bidirectional/sparkfun/spar_168772_b3/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [D4 RED](https://oom.lt/electronic_led_0603_red) · [R2 680](https://oom.lt/electronic_resistor_0603_680_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/analog/diode/sparkfun/spar_168772/README.md) | D1 MBRA140 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/configuration/strap/sparkfun/spar_168772/README.md) | SJ1 VSYS ENABLE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motor supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_b0afee_b10](../../navigation/functional_block/connector/header/sparkfun/spar_b0afee_b10/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Motor windings](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/connector/header/sparkfun/spar_168772/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [edison](../../navigation/functional_block/connector/header/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/header/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/header/edison/sparkfun/spar_239f55/README.md) | U3 EDISON_CONNECTOR_FULLHEADER (unmatched) |
| [B9 · Edison](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [edison](../../navigation/functional_block/connector/host/edison/README.md) / [sparkfun](../../navigation/functional_block/connector/host/edison/sparkfun/README.md) / [spar_239f55](../../navigation/functional_block/connector/host/edison/sparkfun/spar_239f55/README.md) | U2 EDISON_CONNECTOR_FULLMOUNTING_HOLES (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_168772](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_168772/README.md) | U4 TXB0108 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=168772&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_4eaf0d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_4eaf0d/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 value and technology specify TB6612FNG despite TB6621FNG symbol. TXB0108 maps seven control lines. SJ1 offers a diode feed from VSYS to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 204 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Motor supply | VIN and ground reach U1 motor power. Check SJ1 before using the VSYS feed. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Motor windings | Connect loads across A1/A2 and B1/B2 from U1. Each pair also feeds opposing LEDs. |
| [U3](oomp_normalized/presentation/functional_blocks.html#B8) | Edison expansion stack | Passes GP lines, I2C1/6, SPI2, UART1/2, I2S2, SD, clocks, USB and supply controls to the next block. PWM0/1 and GPIO drive U4. |
<!-- catalogue-blocks:end -->
