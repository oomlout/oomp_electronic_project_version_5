# Hardware/BlueSMiRF-ChipAnt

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R7, R8, R9 | 7 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNELSMD | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | BLUETOOTH-RN41 | RN41 | No supported OOMP component family could be inferred. |
| U3 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BlueSMiRF)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [uart](../../navigation/board_pattern/radio/uart/README.md) / [sparkfun](../../navigation/board_pattern/radio/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Blue SMi RF Chip Ant modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Test](#test-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_4cdfb9](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_4cdfb9/README.md) | Q1 MOSFET-NCHANNELSMD (unmatched) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_4cdfb9_b2](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_4cdfb9_b2/README.md) | Q2 MOSFET-NCHANNELSMD (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/indicator/activity/sparkfun/spar_426b34/README.md) | [D2 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_426b34_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_426b34_b4/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_4cdfb9](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_4cdfb9/README.md) | U3 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/analog/capacitor/sparkfun/spar_426b34/README.md) | [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_426b34/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/analog/resistor/sparkfun/spar_426b34/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_426b34_b9](../../navigation/functional_block/analog/resistor/sparkfun/spar_426b34_b9/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rn41](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rn41](../../navigation/functional_block/communication/radio/rn41/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/rn41/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/communication/radio/rn41/sparkfun/spar_426b34/README.md) | U1 BLUETOOTH-RN41 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/configuration/strap/sparkfun/spar_426b34/README.md) | SJ1 SOLDERJUMPERNO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_426b34_b13](../../navigation/functional_block/connector/header/sparkfun/spar_426b34_b13/README.md) | [JP2 M01SMDNS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_4cdfb9](../../navigation/functional_block/connector/header/sparkfun/spar_4cdfb9/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/test/contact/sparkfun/spar_426b34/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 and Q2 shift TX and RTS. RX and CTS use series resistors. SJ1 links CTS to RTS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 81 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | Digital I/O | PIO4 reaches U1 and R9. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Serial access | RX_5V and CTS_5V use R5 and R2. TX_5V and RTS_5V cross Q1 and Q2. |
<!-- catalogue-blocks:end -->
