# Adafruit Bluefruit LE Micro Rev B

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

OOMP matched **24 of 33 eligible references (72.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C9 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C14, C15 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, L0 | 2 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R6, R7, R10 | 4 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6, U$24, U$31, U$32 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| D4 | MBR120 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | ATMEGA32U4-AU | TQFP44 | No supported OOMP component family could be inferred. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| U1 | MBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | JSTPH | JSTPH2 | No supported OOMP component family could be inferred. |
| X3 | microUSB | 4UCONN_20329 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-Micro-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_micro_pcb_adafruit_bluefruit_le_micro_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [bluetooth](../../navigation/board_pattern/mcu_breakout/bluetooth/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/bluetooth/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Bluefruit LE Micro modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Usb filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [adafruit](../../navigation/functional_block/communication/usb_filter/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/communication/usb_filter/adafruit/adaf_47254b/README.md) | X3 microUSB (unmatched) · [R4 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R5 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B11 · Bluetooth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [adafruit](../../navigation/functional_block/communication/radio/bluetooth/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/communication/radio/bluetooth/adafruit/adaf_47254b/README.md) | U1 MBT40 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Diode or](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_47254b/README.md) | [D3 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D4 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
| [B8 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_47254b/README.md) | U2 MIC5225-3.3 (unmatched) · [C6 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_47254b/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3fe99a_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3fe99a_b15/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_47254b_b17](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_47254b_b17/README.md) | [C7 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_47254b_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_47254b_b18/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_47254b_b18](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_47254b_b18/README.md) | [C9 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/indicator/activity/adafruit/adaf_47254b/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0805_blue) · [R10 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/indicator/status/power/adafruit/adaf_47254b/README.md) | [PWR0 GREEN](https://oom.lt/electronic_led_0805_green) · [R6 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_47254b_b5](../../navigation/functional_block/indicator/activity/adafruit/adaf_47254b_b5/README.md) | [D1 RED](https://oom.lt/electronic_led_0805_red) · [R1 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_47254b_b6](../../navigation/functional_block/indicator/activity/adafruit/adaf_47254b_b6/README.md) | [L0 RED](https://oom.lt/electronic_led_0805_red) · [R7 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · ATMEGA32U4-AU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega32u4](../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/controller/microcontroller/atmega32u4/adafruit/adaf_47254b/README.md) | IC1 ATMEGA32U4-AU (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/analog/capacitor/adafruit/adaf_47254b/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [adafruit](../../navigation/functional_block/clock/resonator/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/clock/resonator/adafruit/adaf_47254b/README.md) | Y1 8MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [adafruit](../../navigation/functional_block/connector/battery/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/connector/battery/adafruit/adaf_47254b/README.md) | X1 JSTPH (unmatched) |
| [B13 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/connector/header/adafruit/adaf_47254b/README.md) | [JP1 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B14 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_47254b_b14](../../navigation/functional_block/connector/header/adafruit/adaf_47254b_b14/README.md) | [JP3 HEADER-1X16ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/programming/reset/adafruit/adaf_47254b/README.md) | SW1 SPST_TACT-KMR2 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_27a5af_b18](../../navigation/functional_block/test/contact/adafruit/adaf_27a5af_b18/README.md) | TP1 SWCLK (unmatched) |
| [B22 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_47254b](../../navigation/functional_block/test/contact/adafruit/adaf_47254b/README.md) | TP2 SWDIO (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47254b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [adafruit](../../navigation/functional_block/test/contact/adafruit/README.md) / [adaf_47254b_b23](../../navigation/functional_block/test/contact/adafruit/adaf_47254b_b23/README.md) | TP3 SWDIO (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 exposes SPI, DFU and AVR reset. JP3 exposes BLE IRQ and CS. TP2 shares 4_SWDIO/RST. TP3 is marked SWDIO but reaches FCTRYRST. Y1 is a three-terminal resonator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 186 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | SPI access | Access the synchronous serial bus · Exposes +3V3, 0, 1, A0, A1, A2, A3 and more · connects to IC1 ATMEGA32U4-AU / U1 MBT40 |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | Control and status | Use the control or status pins · Exposes 2, 3, 4_SWDIO/RST, 5, 6, 7_BLE_IRQ, 8_BLE_CS and more · connects to IC1 ATMEGA32U4-AU / U1 MBT40 |
<!-- catalogue-blocks:end -->
