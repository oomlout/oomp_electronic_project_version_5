# Adafruit Sparkle Motion Stick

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

OOMP matched **21 of 32 eligible references (65.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C11, C14, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C7 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R6, R7, R8 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E$1 | — | ADAFRUIT_5MM | No supported OOMP component family could be inferred. |
| IC1 | CH343P | QFN16_3MM | No supported OOMP component family could be inferred. |
| IC2 | ICS-43434 | SPH0645LM4H | No supported OOMP component family could be inferred. |
| IC5 | 74LVC2G34GW | SC70-6L | No supported OOMP component family could be inferred. |
| LED1 | WS2812B_SK6805_1515 | SK6805_1515 | Component family was inferred, but package size was not. |
| O1 | GENERIC_IR_RECV_IRM-H6XXT | IRM-H6XXT | No supported OOMP component family could be inferred. |
| PTC1 | 6V 2A | 0805-NO | No supported OOMP component family could be inferred. |
| Q5 | DUAL NPN | SOT363 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| X1 | USB Plug | USB_A-UGO4DD | No supported OOMP component family could be inferred. |
| X4 | ESP32-MINI-1 | ESP32-MINI-1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Sparkle-Motion-Stick-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_sparkle_motion_stick_pcb_adafruit_sparkle_motion_stick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting_controller](../../navigation/board_pattern/lighting_controller/README.md) / [wifi](../../navigation/board_pattern/lighting_controller/wifi/README.md) / [adafruit](../../navigation/board_pattern/lighting_controller/wifi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Sparkle Motion Stick modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Auto boot](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [adafruit](../../navigation/functional_block/programming/boot/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/programming/boot/adafruit/adaf_6a95c0/README.md) | Q5 DUAL NPN (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · S1 SWITCH-MOMENTARY-2SMD (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LED outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/communication/buffer/adafruit/adaf_6a95c0/README.md) | IC5 74LVC2G34GW (unmatched) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B8 · Infrared](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [infrared](../../navigation/functional_block/communication/infrared/README.md) / [adafruit](../../navigation/functional_block/communication/infrared/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/communication/infrared/adafruit/adaf_6a95c0/README.md) | O1 GENERIC_IR_RECV_IRM-H6XXT (unmatched) |
| [B9 · Ch343](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch343](../../navigation/functional_block/communication/usb_uart/ch343/README.md) / [adafruit](../../navigation/functional_block/communication/usb_uart/ch343/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/communication/usb_uart/ch343/adafruit/adaf_6a95c0/README.md) | IC1 CH343P (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/indicator/status/power/adafruit/adaf_6a95c0/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R9 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/indicator/activity/adafruit/adaf_6a95c0/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_6a95c0/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ESP32-MINI-1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/controller/microcontroller/esp32/adafruit/adaf_6a95c0/README.md) | X4 ESP32-MINI-1 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · RT9080-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/rt9080/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/power_supply/linear_regulator/rt9080/adafruit/adaf_6a95c0/README.md) | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C5 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6a95c0/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6a95c0_b14](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6a95c0_b14/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6a95c0_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6a95c0_b15/README.md) | [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microphone](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [adafruit](../../navigation/functional_block/audio/microphone/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/audio/microphone/adafruit/adaf_6a95c0/README.md) | IC2 ICS-43434 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/connector/terminal/adafruit/adaf_6a95c0/README.md) | [JP1 4pin TERMINAL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/connector/usb/adafruit/adaf_6a95c0/README.md) | X1 USB Plug (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [adafruit](../../navigation/functional_block/protection/overcurrent/adafruit/README.md) / [adaf_6a95c0](../../navigation/functional_block/protection/overcurrent/adafruit/adaf_6a95c0/README.md) | PTC1 6V 2A (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes two buffered outputs and fused +5V. CH343P reaches UART0 and the GPIO0/reset network. O1 supplies INFRARED while IC2 uses a separate digital audio bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 159 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Q5 value specifies dual NPN but device and gate pins specify dual N-channel MOSFET. Verify fitted technology.
<!-- catalogue-blocks:end -->
