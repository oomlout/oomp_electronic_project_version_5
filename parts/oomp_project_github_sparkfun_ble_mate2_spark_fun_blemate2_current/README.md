# Hardware/SparkFun_BLEMate2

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED0 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_16200_ohm`](https://oom.lt/electronic_resistor_0603_16200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | FTDI_BASICPTH | FTDI_BASIC | No supported OOMP component family could be inferred. |
| R7 | 26.7k | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| U1 | BC118 | BC118 | No supported OOMP component family could be inferred. |
| U2 | AP2202-ADJ | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BLE_Mate2)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ble_mate2_spark_fun_blemate2_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [uart](../../navigation/board_pattern/radio/uart/README.md) / [sparkfun](../../navigation/board_pattern/radio/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun BLEMate2 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Adjustable supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2202](../../navigation/functional_block/power_supply/linear_regulator/ap2202/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2202/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/power_supply/linear_regulator/ap2202/sparkfun/spar_eceb99/README.md) | U2 AP2202-ADJ (unmatched) · [R6 16.2k](https://oom.lt/electronic_resistor_0603_16200_ohm) · [R7 26.7k](https://oom.lt/electronic_resistor_0603_26700_ohm) (candidate) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_eceb99/README.md) | [C1 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_eceb99_b17](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_eceb99_b17/README.md) | [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_eceb99/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/indicator/activity/sparkfun/spar_eceb99/README.md) | [LED0 BLUE](https://oom.lt/electronic_led_0603_blue) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_eceb99_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_eceb99_b4/README.md) | LEDS0 JUMPER-PAD-3-NC_BY_PASTE (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/indicator/status/sparkfun/spar_eceb99/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/analog/capacitor/sparkfun/spar_eceb99/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_eceb99/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/analog/resistor/sparkfun/spar_eceb99/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bc118](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bc118](../../navigation/functional_block/communication/radio/bc118/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/bc118/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/communication/radio/bc118/sparkfun/spar_eceb99/README.md) | U1 BC118 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/configuration/strap/sparkfun/spar_eceb99/README.md) | REG0 JUMPER-PAD-2-NC_BY_PASTE (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_eceb99_b10](../../navigation/functional_block/configuration/strap/sparkfun/spar_eceb99_b10/README.md) | INP0 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · FTDI radio serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/connector/contact/sparkfun/spar_eceb99/README.md) | JP1 FTDI_BASICPTH (unmatched) |
| [B12 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_eceb99](../../navigation/functional_block/connector/header/sparkfun/spar_eceb99/README.md) | [JP4 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Module I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_eceb99_b13](../../navigation/functional_block/connector/header/sparkfun/spar_eceb99_b13/README.md) | [JP2 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B14 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eceb99&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_eceb99_b14](../../navigation/functional_block/connector/header/sparkfun/spar_eceb99_b14/README.md) | [JP3 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

REG0 and INP0 select the BC118 rails. RXI uses R1. Q1 shifts TXO. Confirm links before connecting VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 107 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B11) | FTDI radio serial | RXI and TXO accompany CTS, DTR, VIN and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B12) | Serial access | RXI and TXO reach the module through R1 and Q1. Check CTS and DTR. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Module I/O | AIO0–2, PIO3/4/8 and WAKE reach U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | PIO2, PIO5–7 and PIO9–11 reach U1. |
<!-- catalogue-blocks:end -->
