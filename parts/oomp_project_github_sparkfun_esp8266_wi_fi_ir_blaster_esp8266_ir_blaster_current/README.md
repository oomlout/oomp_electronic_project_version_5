# Hardware/esp8266_ir_blaster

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

OOMP matched **19 of 25 eligible references (76.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R4, R8 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5, R7 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_20_ohm`](https://oom.lt/electronic_resistor_0603_20_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s`](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | IR-LED | LTE-302 | Component family was inferred, but package size was not. |
| D3 | 250mA/100V | SOD-323 | Component family was inferred, but package size was not. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | GPIO0 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U2 | 38kHz | TSOP382 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP8266_WiFi_IR_Blaster)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [remote_control](../../navigation/board_pattern/remote_control/README.md) / [infrared](../../navigation/board_pattern/remote_control/infrared/README.md) / [example_0001](../board_pattern_remote_control_infrared/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="esp8266 ir blaster modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0094/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0140/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0164/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0109/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0173/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0115/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0148/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0061/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0059/README.md) |

[Boot](#circuit-1) | [Reset](#circuit-2) | [Illumination](#circuit-3) | [Activity](#circuit-4) | [Microcontroller](#circuit-5) | [Linear regulator](#circuit-6) | [Infrared](#circuit-7) | [Enable bias](#circuit-8) | [Mode bias](#circuit-9) | [UART header](#circuit-10) | [GPIO header](#circuit-11)

<a name="circuit-1"></a>
### Boot · S1 · GPIO0

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0020](../functional_block_programming_boot/example/example_0020/README.md) | S1 GPIO0 (unmatched) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · D3 250mA/100V (unmatched) |

<a name="circuit-2"></a>
### Reset · S2 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0123](../functional_block_programming_reset/example/example_0123/README.md) | S2 RESET (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · JP1 Deep-Sleep (unmatched) |

<a name="circuit-3"></a>
### Illumination · Q1 · 600mA/40V

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Illumination · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [illumination](../../navigation/functional_block/drive/illumination/README.md) / [example_0002](../functional_block_drive_illumination/example/example_0002/README.md) | Q1 600mA/40V (unmatched) · D1 IR-LED (unmatched) · [R6 20](https://oom.lt/electronic_resistor_0603_20_ohm) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Activity · D2 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0445](../functional_block_indicator_activity/example/example_0445/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · U1 · ESP-12S

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [example_0003](../functional_block_controller_microcontroller/example/example_0003/README.md)<br>↳ Local bypass · C1 1.0uF · 3.3V to GND | [U1 ESP-12S](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_module_esp_12s_espressif_esp_12s) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-6"></a>
### Linear regulator · U3 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0087](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md)<br>↳ Input bypass · C3 1.0uF · VIN to GND<br>↳ Output bypass · C4 2.2uF · 3.3V to GND | [U3 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-7"></a>
### Infrared · U2 · 38kHz

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Infrared · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [infrared](../../navigation/functional_block/communication/infrared/README.md) / [example_0002](../functional_block_communication_infrared/example/example_0002/README.md) | U2 38kHz (unmatched) |

<a name="circuit-8"></a>
### Enable bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Enable bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [example_0005](../functional_block_configuration_enable_bias/example/example_0005/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Mode bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Mode bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode_bias](../../navigation/functional_block/configuration/mode_bias/README.md) / [example_0002](../functional_block_configuration_mode_bias/example/example_0002/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Mode bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode_bias](../../navigation/functional_block/configuration/mode_bias/README.md) / [example_0003](../functional_block_configuration_mode_bias/example/example_0003/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### UART header · J1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · UART header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1606](../functional_block_connector_header/example/example_1606/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J1 6_PIN_SERIAL_TARGETNO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### GPIO header · J2 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1607](../functional_block_connector_header/example/example_1607/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J2 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries UART and DTR. D3 reaches IO0 and C2 couples DTR into reset. JP1 links IO16 to reset. J2 takes ADC and GPIO. U2 demodulates IR_IN while Q1 drives D1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 82 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B11) | UART serial | Connect serial transmit and receive lines · Exposes 3.3V, DTR, GND, RXI, TXO · connects to U1 ESP-12S / C2 1.0uF |
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Analog signals + Digital I/O | Exposes 3.3V, ADC, GND, IO2, IO5, IO12, IO14 and more · connects to U1 ESP-12S |
<!-- catalogue-blocks:end -->
