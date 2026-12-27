# Adafruit WINC1500 Breakout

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

OOMP matched **15 of 18 eligible references (83.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_13_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R8 | 1K | RESPACK_4X0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | 74LVC245 | TSSOP20 | No supported OOMP component family could be inferred. |
| U$1 | ATWINC1500_MR210PB | ATWINC1500_MR210PA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ATWINC1500-WiFi-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_atwinc1500_wi_fi_breakout_pcb_adafruit_winc1500_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [wifi](../../navigation/board_pattern/interface/wifi/README.md) / [adafruit](../../navigation/board_pattern/interface/wifi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit WINC1500 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Level translation](#level-translation-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_16be4b/README.md) | R8 1K (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · AP2112-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_16be4b/README.md) | [U2 AP2112-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_16be4b/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_16be4b/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_16be4b_b4](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_16be4b_b4/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_16be4b_b5](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_16be4b_b5/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_16be4b_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_16be4b_b6/README.md) | [R7 100K](https://oom.lt/electronic_resistor_0805_100000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Winc1500](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [wifi](../../navigation/functional_block/communication/radio/wifi/README.md) / [winc1500](../../navigation/functional_block/communication/radio/wifi/winc1500/README.md) / [adafruit](../../navigation/functional_block/communication/radio/wifi/winc1500/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/communication/radio/wifi/winc1500/adafruit/adaf_16be4b/README.md) | U$1 ATWINC1500_MR210PB (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Wi-Fi interface](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/connector/header/adafruit/adaf_16be4b/README.md) | [JP2 HEADER-1X13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_13_pin) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/indicator/status/adafruit/adaf_16be4b/README.md) | [D3 Red](https://oom.lt/electronic_led_0805_red) |
| [B10 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_16be4b_b10](../../navigation/functional_block/indicator/status/adafruit/adaf_16be4b_b10/README.md) | [D2 Yellow](https://oom.lt/electronic_led_0805_yellow) |
| [B11 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_16be4b_b11](../../navigation/functional_block/indicator/status/adafruit/adaf_16be4b_b11/README.md) | [D1 green](https://oom.lt/electronic_led_0805_green) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16be4b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_16be4b](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_16be4b/README.md) | U1 74LVC245 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 translates eight inbound signals. TXD, MISO and IRQ run directly. D1, D2 and D3 monitor GPIO15, GPIO16 and GPIO18.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Wi-Fi interface | RXD, SCK, CS, MOSI, CFG, EN, WAKE and RST cross U1. TXD, MISO and IRQ reach U$1 directly. |
<!-- catalogue-blocks:end -->
