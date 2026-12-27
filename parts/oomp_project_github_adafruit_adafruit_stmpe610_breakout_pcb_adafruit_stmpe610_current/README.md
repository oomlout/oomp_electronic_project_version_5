# Adafruit STMPE610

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

OOMP matched **16 of 19 eligible references (84.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4, U$5 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | STMPE610 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$7 | FPC_4PIN_12969 | FPC_CONN_1MM_DUAL_4P | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-STMPE610-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [touch](../../navigation/board_pattern/input/touch/README.md) / [adafruit](../../navigation/board_pattern/input/touch/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit STMPE610 modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · MOSI interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [adafruit](../../navigation/functional_block/level_translation/diode/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/level_translation/diode/adafruit/adaf_2a641e/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B2 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_2a641e/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B3 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/README.md) / [adaf_2a641e_b3](../../navigation/functional_block/level_translation/mosfet/bus_channel/adafruit/adaf_2a641e_b3/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_2a641e/README.md) | U2 MIC5225-3.3 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [adafruit](../../navigation/functional_block/configuration/address_bias/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/configuration/address_bias/adafruit/adaf_2a641e/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [adafruit](../../navigation/functional_block/connector/flex/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/connector/flex/adafruit/adaf_2a641e/README.md) | U$7 FPC_4PIN_12969 (unmatched) |
| [B7 · Touch controller](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/connector/header/adafruit/adaf_2a641e/README.md) | [JP1 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
| [B8 · Panel +](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_4ca6db_b4](../../navigation/functional_block/connector/header/adafruit/adaf_4ca6db_b4/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Panel -](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_4ca6db_b5](../../navigation/functional_block/connector/header/adafruit/adaf_4ca6db_b5/README.md) | [JP5 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Stmpe610](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [stmpe610](../../navigation/functional_block/input/touch/stmpe610/README.md) / [adafruit](../../navigation/functional_block/input/touch/stmpe610/adafruit/README.md) / [adaf_2a641e](../../navigation/functional_block/input/touch/stmpe610/adafruit/adaf_2a641e/README.md) | U1 STMPE610 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MODE selects the bus. A0 doubles as MISO and SDA doubles as CS. D1 and R5 serve MOSI. GPIO2 and GPIO3 break out separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 64 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch controller | MODE selects SCL/SDA or SCLK and CS with A0/MISO and MOSI. GPIO2, GPIO3 and INT reach U1. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Panel + | X+ and Y+ share U1 and U$7. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Panel - | X- and Y- share U1 and U$7. |
<!-- catalogue-blocks:end -->
