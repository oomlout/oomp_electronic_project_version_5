# Adafruit NeoPXL8 M0 Wing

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

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP5, JP6, JP7, JP8, JP10, JP11 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP12 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| CN2 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| IC1 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC2 | 74VHCT125 | TSSOP14 | No supported OOMP component family could be inferred. |
| IC3 | AP3602 | SOT23-6 | No supported OOMP component family could be inferred. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| NEO_OUT0 | HEADER-2X8 | 2X08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPXL8-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_m0_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting_shield](../../navigation/board_pattern/lighting_shield/README.md) / [parallel](../../navigation/board_pattern/lighting_shield/parallel/README.md) / [adafruit](../../navigation/board_pattern/lighting_shield/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo PXL8 M0 Wing modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pixel drivers](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [led_data](../../navigation/functional_block/drive/led_data/README.md) / [adafruit](../../navigation/functional_block/drive/led_data/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/drive/led_data/adafruit/adaf_9c7a1f/README.md) | IC1 74VHCT125 (unmatched) · [R2 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) |
| [B2 · Pixel drivers](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [led_data](../../navigation/functional_block/drive/led_data/README.md) / [adafruit](../../navigation/functional_block/drive/led_data/adafruit/README.md) / [adaf_9c7a1f_b2](../../navigation/functional_block/drive/led_data/adafruit/adaf_9c7a1f_b2/README.md) | IC2 74VHCT125 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Buffer rail](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [adafruit](../../navigation/functional_block/power_supply/charge_pump/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/power_supply/charge_pump/adafruit/adaf_9c7a1f/README.md) | IC3 AP3602 (unmatched) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B24 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_ea3f5a](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_ea3f5a/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c7a1f/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c7a1f_b5](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c7a1f_b5/README.md) | SJ2 SOLDERJUMPER_2WAY (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c7a1f_b6](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c7a1f_b6/README.md) | SJ3 SOLDERJUMPER_2WAY (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c7a1f_b7](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c7a1f_b7/README.md) | SJ4 SOLDERJUMPER_2WAY (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_9c7a1f_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_9c7a1f_b8/README.md) | SJ5 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [feather](../../navigation/functional_block/connector/feather/README.md) / [adafruit](../../navigation/functional_block/connector/feather/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/connector/feather/adafruit/adaf_9c7a1f/README.md) | MS1 FEATHERWING (unmatched) |
| [B10 · Host SPI and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f/README.md) | [JP12 HEADER-1X10ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B11 · Host G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b11](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b11/README.md) | [JP1 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Host TX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b12](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b12/README.md) | [JP10 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Host RX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b13](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b13/README.md) | [JP11 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Host RESET](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b14](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b14/README.md) | [JP2 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_dc5d6d_b8](../../navigation/functional_block/connector/header/adafruit/adaf_dc5d6d_b8/README.md) | [JP3 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Host AREF](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b16](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b16/README.md) | [JP5 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Host SDA](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b17](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b17/README.md) | [JP6 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B18 · Host SCL](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b18](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b18/README.md) | [JP7 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · Host D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b19](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b19/README.md) | [JP8 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Host I/O and power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b20](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b20/README.md) | [JP9 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B21 · Pixel outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_9c7a1f_b21](../../navigation/functional_block/connector/header/adafruit/adaf_9c7a1f_b21/README.md) | NEO_OUT0 HEADER-2X8 (unmatched) |
| [B22 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [adafruit](../../navigation/functional_block/connector/modular/adafruit/README.md) / [adaf_9c7a1f](../../navigation/functional_block/connector/modular/adafruit/adaf_9c7a1f/README.md) | CN1 RJ45_V_UNSH (unmatched) |
| [B23 · Modular](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c7a1f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [adafruit](../../navigation/functional_block/connector/modular/adafruit/README.md) / [adaf_9c7a1f_b23](../../navigation/functional_block/connector/modular/adafruit/adaf_9c7a1f_b23/README.md) | CN2 RJ45_V_UNSH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

M0 uses five TCC links. CN1 and CN2 carry pixel signals with returns. IC3 uses C3 across its pump pins. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B9) | Feather M0 pixel control | Check the five TCC links for signal selection before driving the parallel pixel channels. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B10) | Host SPI and GPIO | MOSI, MISO, SCK and A0–5 run to the Feather row. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | Host G | G contact reaches MS1. Check the per-pin map for selection links. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B12) | Host TX | TX contact reaches MS1. Check the per-pin map for selection links. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B13) | Host RX | RX contact reaches MS1. Check the per-pin map for selection links. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Host RESET | RESET contact reaches MS1. Check the per-pin map for selection links. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B16) | Host AREF | AREF contact reaches MS1. Check the per-pin map for selection links. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B17) | Host SDA | SDA contact reaches MS1. Check the per-pin map for selection links. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B18) | Host SCL | SCL contact reaches MS1. Check the per-pin map for selection links. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B19) | Host D5 | D5 contact reaches MS1. Check the per-pin map for selection links. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B20) | Host I/O and power | D6 and D9–13 share EN, USB and VBAT on MS1. |
| [NEO_OUT0](oomp_normalized/presentation/functional_blocks.html#B21) | Pixel outputs | NEO0–7 fan out from R2 and R1 to CN2 and CN1. |
<!-- catalogue-blocks:end -->
