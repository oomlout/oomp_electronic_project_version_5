# Hardware/SparkFun_AVR_Stick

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

OOMP matched **15 of 18 eligible references (83.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_white`](https://oom.lt/electronic_led_0603_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_68_ohm`](https://oom.lt/electronic_resistor_0402_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | TINY85S | SOIC8 | No supported OOMP component family could be inferred. |
| JP3 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| X1 | USBPCB | USB-A-PCB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/AVR_Stick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_avr_stick_spark_fun_avr_stick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb](../../navigation/board_pattern/mcu_breakout/usb/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/usb/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun AVR Stick modules">](oomp_normalized/presentation/module_square.svg)

[Controller](#controller-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ATtiny85](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/spar_a7d846/README.md) | IC1 TINY85S (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · D+ branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/communication/usb/series/sparkfun/spar_a7d846/README.md) | [R1 68](https://oom.lt/electronic_resistor_0402_68_ohm) · [LED1 Blue](https://oom.lt/electronic_led_0603_blue) |
| [B3 · D- branch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [series](../../navigation/functional_block/communication/usb/series/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/series/sparkfun/README.md) / [spar_a7d846_b3](../../navigation/functional_block/communication/usb/series/sparkfun/spar_a7d846_b3/README.md) | [R2 68](https://oom.lt/electronic_resistor_0402_68_ohm) · [LED2 Blue](https://oom.lt/electronic_led_0603_blue) |
| [B6 · Data bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [data_bias](../../navigation/functional_block/communication/usb/data_bias/README.md) / [sparkfun](../../navigation/functional_block/communication/usb/data_bias/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/communication/usb/data_bias/sparkfun/spar_a7d846/README.md) | [R3 1.5K](https://oom.lt/electronic_resistor_0402_1500_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/indicator/activity/sparkfun/spar_a7d846/README.md) | [LED3 White?](https://oom.lt/electronic_led_0603_white) · [R4 470](https://oom.lt/electronic_resistor_0402_470_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_a7d846_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_a7d846_b5/README.md) | [LED4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R5 470](https://oom.lt/electronic_resistor_0402_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · VCC tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b8](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b8/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_13a568_b9](../../navigation/functional_block/connector/header/sparkfun/spar_13a568_b9/README.md) | [JP5 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · AVR control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/connector/header/sparkfun/spar_a7d846/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Shared ISP pins](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a7d846_b10](../../navigation/functional_block/connector/header/sparkfun/spar_a7d846_b10/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/connector/usb/sparkfun/spar_a7d846/README.md) | X1 USBPCB (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7d846&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_a7d846](../../navigation/functional_block/programming/isp/sparkfun/spar_a7d846/README.md) | JP3 AVR_SPI_PRG_6PTH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

LED1 and LED2 directly load USB-D+ and USB-D- to GND. R3 pulls up USB-D-. Check the shared ISP signals before use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 50 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | VCC tap | VCC reaches the USB edge VBUS. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B8) | Return | GND connects to IC1 and USB ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | AVR control | D4 and D3 reach PB4 and PB3. RST reaches IC1 and JP3. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | Shared ISP pins | D+, D- and D1 share SCK, MOSI and MISO with JP3. R1 and R2 lead to USB. |
<!-- catalogue-blocks:end -->
