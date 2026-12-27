# Hardware/microSD_Shield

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_R3_SHIELDNOLABELS | UNO_R3_SHIELD_NOLABELS | No supported OOMP component family could be inferred. |
| U3 | HEX_CONVERTER | SO016 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/microSD_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_sd_shield_micro_sd_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage_shield](../../navigation/board_pattern/storage_shield/README.md) / [spi](../../navigation/board_pattern/storage_shield/spi/README.md) / [sparkfun](../../navigation/board_pattern/storage_shield/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="micro SD Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/indicator/status/power/sparkfun/spar_85d77b/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/configuration/strap/sparkfun/spar_85d77b/README.md) | SJ1 SOLDERJUMPERNC (unmatched) |
| [B3 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_85d77b_b3](../../navigation/functional_block/configuration/strap/sparkfun/spar_85d77b_b3/README.md) | SJ2 SOLDERJUMPERNC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/connector/arduino/sparkfun/spar_85d77b/README.md) | U2 ARDUINO_R3_SHIELDNOLABELS (unmatched) |
| [B5 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5abc24_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5abc24_b6/README.md) | [JP6 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B6 · Host serial row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_d7dd06_b13](../../navigation/functional_block/connector/header/sparkfun/spar_d7dd06_b13/README.md) | [JP4 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B7 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/connector/header/sparkfun/spar_85d77b/README.md) | [JP7 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B8 · Card and host buses](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_85d77b_b8](../../navigation/functional_block/connector/header/sparkfun/spar_85d77b_b8/README.md) | [JP5 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/input/switch/sparkfun/spar_85d77b/README.md) | S1 TAC_SWITCHSMD (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Integrated](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/level_translation/integrated/sparkfun/spar_85d77b/README.md) | U3 HEX_CONVERTER (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/memory/removable/sparkfun/spar_85d77b/README.md) | U1 USD-SOCKETNEW (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_85d77b/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_85d77b/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fe0019_b21](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fe0019_b21/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=85d77b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_85d77b](../../navigation/functional_block/programming/debug_port/sparkfun/spar_85d77b/README.md) | J1 AVR_SPI_PRG_6NS (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers CS, MOSI and SCK to the card. MISO returns directly. Check SJ1/2 routing for SDA and SCL.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 113 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B4) | Arduino storage bus | MISO, MOSI, SCK and CS carry card traffic alongside digital I/O and power. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B5) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B6) | Host serial row | RX and TX share D2–7. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B7) | Power and control | VIN, IOREF, RES and supply contacts reach the host. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Card and host buses | SCK, MOSI, MISO and CS serve the card. SCL and SDA also reach this row. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B15) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
