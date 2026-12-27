# Hardware/MicroView/SparkFun_MicroView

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

OOMP matched **14 of 21 eligible references (66.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C5, C6 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C7, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | OLED_SCREEN | OLED-SCREEN | Component family was inferred, but package size was not. |
| J2 | MICROVIEW-16 | MV-DIP16 | No supported OOMP component family could be inferred. |
| OLED1 | OLED0.66 | OLED-0.66-64X48 | Component family was inferred, but package size was not. |
| U1 | MIC5205 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | SPX3819M5-L-5-0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| Y2 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroView)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_controller](../../navigation/board_pattern/display_controller/README.md) / [oled](../../navigation/board_pattern/display_controller/oled/README.md) / [sparkfun](../../navigation/board_pattern/display_controller/oled/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Micro View modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OLED support](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [sparkfun](../../navigation/functional_block/display/panel/oled/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/display/panel/oled/sparkfun/spar_6b229a/README.md) | OLED1 OLED0.66 (unmatched) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [C10 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) · [R2 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_6b229a/README.md) | U3 ATMEGA328P (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · SPX3819M5-L-5-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_6b229a/README.md) | U2 SPX3819M5-L-5-0 (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B4 · MIC5205 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_6b229a/README.md) | U1 MIC5205 3.3V (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_6b229a/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_6b229a/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/clock/resonator/sparkfun/spar_6b229a/README.md) | Y2 16MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microview](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microview](../../navigation/functional_block/connector/microview/README.md) / [sparkfun](../../navigation/functional_block/connector/microview/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/connector/microview/sparkfun/spar_6b229a/README.md) | J2 MICROVIEW-16 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_6b229a/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_6b229a](../../navigation/functional_block/test/contact/sparkfun/spar_6b229a/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_6b229a_b11](../../navigation/functional_block/test/contact/sparkfun/spar_6b229a_b11/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_6b229a_b12](../../navigation/functional_block/test/contact/sparkfun/spar_6b229a_b12/README.md) | TP3 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 takes analog, serial, GPIO and MCU reset. TP1 to TP3 expose SPI. D7 is OLED reset while D4 controls panel power. D11 and D13 have series resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 120 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U2 SPX3819M5-L-5-0 value differs from the MIC5219 symbol. Confirm variant.
<!-- catalogue-blocks:end -->
