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

OOMP matched **22 of 32 eligible references (68.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C11, C14, C15 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C7 | 3 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C10 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC5 | 1 | [`electronic_ic_logic_dual_buffer_tssop_6_nexperia_74lvc2g34gw_125`](https://oom.lt/electronic_ic_logic_dual_buffer_tssop_6_nexperia_74lvc2g34gw_125) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [controller](../../navigation/board_pattern/lighting/controller/README.md) / [example_0008](../board_pattern_lighting_controller/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Sparkle Motion Stick modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²S](../interface_audio_i2s/example/example_0016/README.md) · [UART](../interface_digital_uart/example/example_0226/README.md) · [USB data](../interface_digital_usb/example/example_0155/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0340/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0380/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0245/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0386/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0334/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0153/README.md) |

**Still to verify** · Q5 value specifies dual NPN but device and gate pins specify dual N-channel MOSFET. Verify fitted technology.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Boot](#circuit-1) | [Buffer](#circuit-2) | [Indicator](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Microphone](#circuit-7) | [Infrared](#circuit-8) | [Usb uart](#circuit-9) | [Terminal](#circuit-10) | [USB](#circuit-11) | [Addressable LED](#circuit-12) | [+5V rail bypass](#circuit-13) | [Overcurrent](#circuit-14)

<a name="circuit-1"></a>
### Boot · Q5 · DUAL NPN

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · Q5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0011](../functional_block_programming_boot/example/example_0011/README.md) | Q5 DUAL NPN (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · S1 SWITCH-MOMENTARY-2SMD (unmatched) |

<a name="circuit-2"></a>
### Buffer · IC5 · 74LVC2G34GW

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buffer · IC5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [example_0005](../functional_block_communication_buffer/example/example_0005/README.md) | [IC5 74LVC2G34GW](https://oom.lt/electronic_ic_logic_dual_buffer_tssop_6_nexperia_74lvc2g34gw_125) · [R13 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R14 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

<a name="circuit-3"></a>
### Indicator · D4 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0051](../functional_block_indicator_status_power/example/example_0051/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R9 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-4"></a>
### Activity · D3 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0153](../functional_block_indicator_activity/example/example_0153/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · X4 · ESP32-MINI-1

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · X4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0014](../functional_block_controller_microcontroller_esp32/example/example_0014/README.md) | X4 ESP32-MINI-1 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C11 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C15 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U2 · RT9080-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_rt9080/example/example_0004/README.md)<br>↳ Input bypass · C5 22uF · +5V to GND | [U2 RT9080-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33) · [C5 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-7"></a>
### Microphone · IC2 · ICS-43434

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microphone · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0003](../functional_block_audio_microphone/example/example_0003/README.md) | IC2 ICS-43434 (unmatched) |

<a name="circuit-8"></a>
### Infrared · O1 · GENERIC_IR_RECV_IRM-H6XXT

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Infrared · O1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [infrared](../../navigation/functional_block/communication/infrared/README.md) / [example_0001](../functional_block_communication_infrared/example/example_0001/README.md) | O1 GENERIC_IR_RECV_IRM-H6XXT (unmatched) |

<a name="circuit-9"></a>
### Usb uart · IC1 · CH343P

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Usb uart · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch343](../../navigation/functional_block/communication/usb_uart/ch343/README.md) / [example_0001](../functional_block_communication_usb_uart_ch343/example/example_0001/README.md)<br>↳ Local bypass · C10 1uF · 3.3V to GND (inferred, 1.99 mm) | IC1 CH343P (unmatched) |
| [B13 · Local bypass for IC1 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0434](../functional_block_power_supply_bypass/example/example_0434/README.md) | [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-10"></a>
### Terminal · JP1 · 4pin TERMINAL

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Terminal · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0060](../functional_block_connector_terminal/example/example_0060/README.md) | [JP1 4pin TERMINAL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-11"></a>
### USB · X1 · USB Plug

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0076](../functional_block_connector_usb/example/example_0076/README.md) | X1 USB Plug (unmatched) |

<a name="circuit-12"></a>
### Addressable LED · LED1 · WS2812B_SK6805_1515

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Addressable LED · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0024](../functional_block_indicator_addressable_led/example/example_0024/README.md) | LED1 WS2812B_SK6805_1515 (unmatched) |

<a name="circuit-13"></a>
### +5V rail bypass · 2 × 22uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · +5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0435](../functional_block_power_supply_bypass/example/example_0435/README.md) | [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B15 · +5V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0436](../functional_block_power_supply_bypass/example/example_0436/README.md) | [C7 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |

<a name="circuit-14"></a>
### Overcurrent · PTC1 · 6V 2A

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Overcurrent · PTC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6a95c0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0005](../functional_block_protection_overcurrent/example/example_0005/README.md) | PTC1 6V 2A (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes two buffered outputs and fused +5V. CH343P reaches UART0 and the GPIO0/reset network. O1 supplies INFRARED while IC2 uses a separate digital audio bus.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 159 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Q5 value specifies dual NPN but device and gate pins specify dual N-channel MOSFET. Verify fitted technology.
<!-- catalogue-blocks:end -->
