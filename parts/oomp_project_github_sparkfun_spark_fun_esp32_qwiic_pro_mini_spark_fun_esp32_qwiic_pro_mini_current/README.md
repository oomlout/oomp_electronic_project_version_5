# Hardware/SparkFun_ESP32_Qwiic_Pro_Mini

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 83 other references. The PCB contains 82 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J5 | Qwiic_Vertical | SparkFun-Connector:JST_SMD_1.0mm-4_Vertical | No supported OOMP component family could be inferred. |
| SW1 | Reset | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| SW2 | Boot | SparkFun-Switch:Push_SMD_4.6x2.8mm_h2.5mm | No supported OOMP component family could be inferred. |
| U1 | ESP32-PICO-V3-02 | SparkFun-RF:ESP32-PICO-MINI | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_ESP32_Qwiic_Pro_Mini)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_esp32_qwiic_pro_mini_spark_fun_esp32_qwiic_pro_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wifi](../../navigation/board_pattern/mcu_breakout/wifi/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wifi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Qwiic Pro Mini - ESP32 modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/programming/reset/sparkfun/spar_7c6de6/README.md) | SW1 Reset (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · Boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [sparkfun](../../navigation/functional_block/programming/boot/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/programming/boot/sparkfun/spar_7c6de6/README.md) | SW2 Boot (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Qwiic bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_7c6de6/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/indicator/activity/sparkfun/spar_7c6de6/README.md) | [D1 Green](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/indicator/status/power/sparkfun/spar_7c6de6/README.md) | [D2 Red](https://oom.lt/electronic_led_0603_red) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 PWR (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ESP32-PICO-V3-02](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/controller/microcontroller/esp32/sparkfun/spar_7c6de6/README.md) | U1 ESP32-PICO-V3-02 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · AP2112K-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_7c6de6/README.md) | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ESP32 pins and rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/connector/header/sparkfun/spar_7c6de6/README.md) | [J2 Conn_01x12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B8 · ESP32 pins and reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_7c6de6_b8](../../navigation/functional_block/connector/header/sparkfun/spar_7c6de6_b8/README.md) | [J3 Conn_01x12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B9 · Qwiic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_7c6de6/README.md) | J5 Qwiic_Vertical (unmatched) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c6de6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_7c6de6](../../navigation/functional_block/connector/uart/sparkfun/spar_7c6de6/README.md) | [J1 Conn_01x06](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 takes TX and RX. J2 carries analog-capable GPIO and J3 repeats reset. J5 uses ESP_5 and ESP_15 with pull-ups. SW2 shares ESP_0/STAT with D1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 130 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B7) | ESP32 pins and rails | GPIO 25, 26, 32 to 35 and 37 to 39 accompany VCC, +3.3V and ground. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | ESP32 pins and reset | GPIO 4, 7, 8, 13, 14, 19 to 22 and 27 accompany reset and ground. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B10) | UART serial | Connect serial transmit and receive lines · Exposes ESP_1/TX, ESP_3/RX, GND, VCC · connects to U1 ESP32-PICO-V3-02 |
<!-- catalogue-blocks:end -->
