# Adafruit NeoKey 1x4 QT I2C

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

OOMP matched **22 of 32 eligible references (68.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 57 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R7 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$3, U$17, U$19, U$21 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| IC3 | 741G125DBVAHCT | SOT23-5 | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED2 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED3 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| LED4 | WS2812B_SK6812E | NEO3535_REVERSE | Component family was inferred, but package size was not. |
| SW1 | SWITCH_PUSHBUTTON_KAILH_SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_PUSHBUTTON_KAILH_SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_PUSHBUTTON_KAILH_SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTON_KAILH_SOCKET | KAILH_SOCKET | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoKey-1x4-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_key_1x4_pcb_adafruit_neo_key_1x4_qt_i2_c_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [keypad](../../navigation/board_pattern/input/keypad/README.md) / [i2c](../../navigation/board_pattern/input/keypad/i2c/README.md) / [adafruit](../../navigation/board_pattern/input/keypad/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo Key 1x4 QT I2 C modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Level translation](#level-translation-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_209126](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_209126/README.md) | LED1 WS2812B_SK6812E (unmatched) · LED2 WS2812B_SK6812E (unmatched) · LED3 WS2812B_SK6812E (unmatched) · LED4 WS2812B_SK6812E (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_939e98](../../navigation/functional_block/indicator/status/power/adafruit/adaf_939e98/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/communication/buffer/adafruit/adaf_dd3878/README.md) | IC3 74AHCT1G125DBV (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_dd3878/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) · [JP5 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_939e98](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_939e98/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |
| [B9 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_e56f1b_b7](../../navigation/functional_block/configuration/address/adafruit/adaf_e56f1b_b7/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B10 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_e56f1b](../../navigation/functional_block/configuration/address/adafruit/adaf_e56f1b/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B11 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_640186](../../navigation/functional_block/configuration/address/adafruit/adaf_640186/README.md) | SJ4 SOLDERJUMPER (unmatched) |
| [B12 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/configuration/address/adafruit/adaf_dd3878/README.md) | SJ5 SOLDERJUMPER (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bus translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [adafruit](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/README.md) / [adaf_8c38e5_b3](../../navigation/functional_block/level_translation/mosfet/dual_i2c/adafruit/adaf_8c38e5_b3/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ATSAMD09D14A-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09d14amu](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/adaf_dd3878/README.md) | IC2 ATSAMD09D14A-MU (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_dd3878/README.md) | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_bcd36b_b7](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_bcd36b_b7/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2fd1b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2fd1b/README.md) | [C7 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/input/switch/adafruit/adaf_dd3878/README.md) | SW1 SWITCH_PUSHBUTTON_KAILH_SOCKET (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dd3878_b14](../../navigation/functional_block/input/switch/adafruit/adaf_dd3878_b14/README.md) | SW2 SWITCH_PUSHBUTTON_KAILH_SOCKET (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dd3878_b15](../../navigation/functional_block/input/switch/adafruit/adaf_dd3878_b15/README.md) | SW3 SWITCH_PUSHBUTTON_KAILH_SOCKET (unmatched) |
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_dd3878_b16](../../navigation/functional_block/input/switch/adafruit/adaf_dd3878_b16/README.md) | SW4 SWITCH_PUSHBUTTON_KAILH_SOCKET (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Debug bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_bias](../../navigation/functional_block/programming/debug_bias/README.md) / [adafruit](../../navigation/functional_block/programming/debug_bias/adafruit/README.md) / [adaf_640186](../../navigation/functional_block/programming/debug_bias/adafruit/adaf_640186/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_dd3878](../../navigation/functional_block/test/contact/adafruit/adaf_dd3878/README.md) | TP5 TESTPOINTROUND1.5MM (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_dd3878_b24](../../navigation/functional_block/test/contact/adafruit/adaf_dd3878_b24/README.md) | TP6 TESTPOINTROUND1.5MM (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd3878&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_dd3878_b25](../../navigation/functional_block/test/contact/adafruit/adaf_dd3878_b25/README.md) | TP7 TESTPOINTROUND1.5MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 and JP5 expose INT and both supply domains. TP5 to TP7 carry SWD and reset. SW1 through SW4 map to D through A. IC3 buffers LED_3V to NEO_IN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to JP5 HEADER-1X670MIL / CONN3 STEMMA_I2C_QT |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, INT, SCL, SDA, VCC · connects to JP1 HEADER-1X670MIL / CONN3 STEMMA_I2C_QT |
<!-- catalogue-blocks:end -->
