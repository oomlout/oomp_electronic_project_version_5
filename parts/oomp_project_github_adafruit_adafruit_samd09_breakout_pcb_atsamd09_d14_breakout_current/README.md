# ATSAMD09D14 Breakout rev B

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

OOMP matched **12 of 15 eligible references (80.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ATSAMD09D14A-MU | QFN24_4MM | No supported OOMP component family could be inferred. |
| SW1 | KMR2 | BTN_KMR2_4.6X2.8 | No supported OOMP component family could be inferred. |
| U1 | AP2112K | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-SAMD09-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [samd](../../navigation/board_pattern/mcu_breakout/samd/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/samd/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ATSAMD09 D14 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/indicator/status/power/adafruit/adaf_14b339/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0805_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/indicator/activity/adafruit/adaf_14b339/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATSAMD09D14A-MU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd09d14amu](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/controller/microcontroller/atsamd09d14amu/adafruit/adaf_14b339/README.md) | IC1 ATSAMD09D14A-MU (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2112K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/adafruit/adaf_14b339/README.md) | U1 AP2112K (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_14b339/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_14b339_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_14b339_b6/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SWD debug](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/connector/header/adafruit/adaf_14b339/README.md) | [JP1 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B8 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_14b339_b8](../../navigation/functional_block/connector/header/adafruit/adaf_14b339_b8/README.md) | [JP3 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Debug bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_bias](../../navigation/functional_block/programming/debug_bias/README.md) / [adafruit](../../navigation/functional_block/programming/debug_bias/adafruit/README.md) / [adaf_e56f1b](../../navigation/functional_block/programming/debug_bias/adafruit/adaf_e56f1b/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_14b339](../../navigation/functional_block/programming/reset/adafruit/adaf_14b339/README.md) | SW1 KMR2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 exposes PA02 to PA11 and PA14 to PA15. JP1 adds the upper GPIO, SWCLK, SWDIO and reset beside both supplies. R4 and R5 bias PA22 and PA23.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 78 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | SWD debug | Connect a debugger to clock and data · Exposes +5V, 3.3V, GND, PA16, PA17, PA22, PA23 and more · connects to IC1 ATSAMD09D14A-MU / SW1 KMR2 |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Digital I/O | Connect external digital inputs or outputs · Exposes PA02, PA03, PA04, PA05, PA06, PA07, PA08 and more · connects to IC1 ATSAMD09D14A-MU |
<!-- catalogue-blocks:end -->
