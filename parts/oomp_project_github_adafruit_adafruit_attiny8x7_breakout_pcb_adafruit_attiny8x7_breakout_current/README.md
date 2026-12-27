# Adafruit ATtiny8x7 Breakout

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

OOMP matched **11 of 13 eligible references (84.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | ATTINY8X7-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| U1 | ap2112 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ATtiny8x7-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_attiny8x7_breakout_pcb_adafruit_attiny8x7_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/avr/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ATtiny8x7 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Configuration](#configuration-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Programming](#programming-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [adafruit](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/connector/i2c/stemma_qt/adafruit/adaf_ee2afd/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP3 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B5 · UPDI programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/connector/header/adafruit/adaf_ee2afd/README.md) | [JP1 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_ee2afd/README.md) | [R6 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATTINY8X7-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny8](../../navigation/functional_block/controller/microcontroller/attiny8/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/attiny8/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/controller/microcontroller/attiny8/adafruit/adaf_ee2afd/README.md) | IC2 ATTINY8X7-MU (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ap2112](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112](../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/power_supply/linear_regulator/ap2112/adafruit/adaf_ee2afd/README.md) | U1 ap2112 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B8 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [adafruit](../../navigation/functional_block/power_supply/rail_selector/adafruit/README.md) / [adaf_f98347](../../navigation/functional_block/power_supply/rail_selector/adafruit/adaf_f98347/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/indicator/status/adafruit/adaf_ee2afd/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) |
| [B7 · Status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [adafruit](../../navigation/functional_block/indicator/status/adafruit/README.md) / [adaf_ee2afd_b7](../../navigation/functional_block/indicator/status/adafruit/adaf_ee2afd_b7/README.md) | [D4 red](https://oom.lt/electronic_led_0603_red) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Updi bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee2afd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [updi_bias](../../navigation/functional_block/programming/updi_bias/README.md) / [adafruit](../../navigation/functional_block/programming/updi_bias/adafruit/README.md) / [adaf_ee2afd](../../navigation/functional_block/programming/updi_bias/adafruit/adaf_ee2afd/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 carries UART, I2C and GPIO including 20. JP1 carries UPDI, rails and GPIO 12 to 19. R6 serves both bus lines and LEDs. SJ1 selects VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 89 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B1) | I²C access + UART serial | Exposes 0, 1, 2, 3, 5, 6, 7 and more · connects to IC2 ATTINY8X7-MU / CONN3 STEMMA_I2C_QT |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | UPDI programming | Exposes 3.3V, 12, 13, 14, 15, 16, 17 and more · connects to IC2 ATTINY8X7-MU / R1 10k |
<!-- catalogue-blocks:end -->
