# Hardware/Arduino-Pro-Mini

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 29 footprints. The last render placed 12 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R2, R11 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 8/16/20MHz | RESONATOR-SMD-1_1 | Component family was inferred, but package size was not. |
| R1 | RESISTOR0603-RES | 0603-RES | The component value could not be normalized into an OOMP ID. |
| R3 | RESISTOR0603-RES | 0603-RES | The component value could not be normalized into an OOMP ID. |
| S1 | Reset | TACTILE-SWITCH-SMD-ALT01 | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPERNC | SJ_2S | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_Pro_Mini_328)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_mini_328_arduino_pro_mini_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [spi](../../navigation/board_pattern/mcu_breakout/spi/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Arduino Pro Mini 328 modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ATmega328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/avr/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/avr/atmega328/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/controller/microcontroller/avr/atmega328/sparkfun/spar_59779d/README.md) | U1 ATMEGA328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I/O headers](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [breakout](../../navigation/functional_block/connector/header/breakout/README.md) / [sparkfun](../../navigation/functional_block/connector/header/breakout/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/connector/header/breakout/sparkfun/spar_59779d/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) · [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) · [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) · [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B3 · FTDI Basic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart_six](../../navigation/functional_block/connector/header/uart_six/README.md) / [sparkfun](../../navigation/functional_block/connector/header/uart_six/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/connector/header/uart_six/sparkfun/spar_59779d/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [dtr](../../navigation/functional_block/programming/reset/dtr/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/dtr/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/programming/reset/dtr/sparkfun/spar_59779d/README.md) | S1 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [three_pad](../../navigation/functional_block/clock/resonator/three_pad/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/three_pad/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/clock/resonator/three_pad/sparkfun/spar_59779d/README.md) | Q1 8/16/20MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · A4 and A5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_59779d/README.md) | R1 RESISTOR0603-RES (unmatched) · R3 RESISTOR0603-RES (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · MIC5205](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_59779d/README.md) | U2 MIC5205 (unmatched) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B8 · VCC isolation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_isolation](../../navigation/functional_block/power_supply/rail_isolation/README.md) / [two_pad](../../navigation/functional_block/power_supply/rail_isolation/two_pad/README.md) / [paste](../../navigation/functional_block/power_supply/rail_isolation/two_pad/paste/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_isolation/two_pad/paste/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/power_supply/rail_isolation/two_pad/paste/sparkfun/spar_59779d/README.md) | SJ1 SOLDERJUMPERNC (unmatched) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Red LED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_59779d/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Green LED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59779d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sck](../../navigation/functional_block/indicator/activity/sck/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sck/sparkfun/README.md) / [spar_59779d](../../navigation/functional_block/indicator/activity/sck/sparkfun/spar_59779d/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 exposes analog and digital I/O. SJ1 links the MIC5205 output and red LED supply to VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 106 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify SJ1, the fitted voltage and resonator option, and the population and values of R1 and R3.
<!-- catalogue-blocks:end -->
