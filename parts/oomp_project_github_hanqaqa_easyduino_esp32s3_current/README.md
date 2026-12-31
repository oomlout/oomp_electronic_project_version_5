# ESP32S3/Easyduino_ESP32S3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **34 of 35 eligible references (97.1%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 35 footprints. The last render placed 30 component models. Check model coverage for D3, D2, U2, J2, J1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C8, C9 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7, C10 | 3 | [`electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D4 | 2 | [`electronic_led_0402_blue`](https://oom.lt/electronic_led_0402_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2, D3 | 2 | [`electronic_diode_schottky_0402`](https://oom.lt/electronic_diode_schottky_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J1, J2 | 2 | [`electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073`](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_bipolar_npn`](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4, R5, R10 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R6, R7, R8, R11 | 6 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R9 | 1 | [`electronic_resistor_0402_2400_ohm`](https://oom.lt/electronic_resistor_0402_2400_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1, SW2 | 2 | [`electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016`](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8`](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U3 | 1 | [`electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102n_a01_gqfn28r`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102n_a01_gqfn28r) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U5 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | ESP32-S3-DevKitC | Espressif:ESP32-S3-DevKitC | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **21 DRC violations** (16 errors and 5 warnings) and **0 unconnected items**. 0 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Hanqaqa/Easyduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_hanqaqa_easyduino_esp32s3_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0029](../board_pattern_mcu_esp32/example/example_0029/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32S3 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0262/README.md) |
| [Component role](../component_role/README.md) | [USB-C CC termination resistor](../component_role_connector_usb_cc_termination_resistor/example/example_0066/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0203/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0583/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0650/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0568/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0261/README.md) |

[USB configuration](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Microcontroller](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Rail bias](#circuit-8) | [Resistor](#circuit-9) | [Transistor](#circuit-10) | [Usb uart](#circuit-11) | [GPIO header](#circuit-12) | [Switch](#circuit-13) | [VBUS rail bypass](#circuit-14) | [+3.3V rail bypass](#circuit-15)

<a name="circuit-1"></a>
### USB configuration · 2 × USB_C_Receptacle_USB2.0

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB configuration · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0178](../functional_block_connector_usb/example/example_0178/README.md) | [J1 USB_C_Receptacle_USB2.0](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) · [R2 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R3 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B2 · USB configuration · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0179](../functional_block_connector_usb/example/example_0179/README.md) | [J2 USB_C_Receptacle_USB2.0](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin_shou_han_type_c_16pin_2md_073) · [R7 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R8 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-2"></a>
### Indicator · D1 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0144](../functional_block_indicator_status_power/example/example_0144/README.md) | [D1 LED](https://oom.lt/electronic_led_0402_blue) · [R6 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-3"></a>
### Activity · D4 · LED

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0349](../functional_block_indicator_activity/example/example_0349/README.md) | [D4 LED](https://oom.lt/electronic_led_0402_blue) · [R9 2.4k](https://oom.lt/electronic_resistor_0402_2400_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ESP32-S3-WROOM-1

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0035](../functional_block_controller_microcontroller_esp32/example/example_0035/README.md) | [U1 ESP32-S3-WROOM-1](https://oom.lt/electronic_ic_microcontroller_wifi_bluetooth_8_mb_flash_esp32_s3_wroom_1_espressif_esp32_s3_wroom_1_n8) |

<a name="circuit-5"></a>
### Linear regulator · U5 · AMS1117-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ams1117](../../navigation/functional_block/power_supply/linear_regulator/ams1117/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_ams1117/example/example_0002/README.md) | [U5 AMS1117-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) · [C6 22u](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt) · [C7 22u](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt) |

<a name="circuit-6"></a>
### Capacitor · 4 × 100n

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0699](../functional_block_analog_capacitor/example/example_0699/README.md) | [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B8 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0701](../functional_block_analog_capacitor/example/example_0701/README.md) | [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0701](../functional_block_analog_capacitor/example/example_0701/README.md) | [C8 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B10 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0700](../functional_block_analog_capacitor/example/example_0700/README.md) | [C9 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### Diode · 2 × D_Schottky

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0318](../functional_block_analog_diode/example/example_0318/README.md) | [D2 D_Schottky](https://oom.lt/electronic_diode_schottky_0402) |
| [B12 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0319](../functional_block_analog_diode/example/example_0319/README.md) | [D3 D_Schottky](https://oom.lt/electronic_diode_schottky_0402) |

<a name="circuit-8"></a>
### Rail bias · 2 × 10k · 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0759](../functional_block_analog_rail_bias/example/example_0759/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B14 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0757](../functional_block_analog_rail_bias/example/example_0757/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B15 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0758](../functional_block_analog_rail_bias/example/example_0758/README.md) | [R11 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-9"></a>
### Resistor · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0412](../functional_block_analog_resistor/example/example_0412/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B17 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0413](../functional_block_analog_resistor/example/example_0413/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-10"></a>
### Transistor · 2 × Q_NPN_BCE

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0124](../functional_block_analog_transistor/example/example_0124/README.md) | [Q1 Q_NPN_BCE](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) |
| [B19 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0125](../functional_block_analog_transistor/example/example_0125/README.md) | [Q2 Q_NPN_BCE](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) |

<a name="circuit-11"></a>
### Usb uart · U3 · CP2102N-Axx-xQFN28

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Usb uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [example_0005](../functional_block_communication_usb_uart_cp2102/example/example_0005/README.md) | [U3 CP2102N-Axx-xQFN28](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_qfn_28_5_mm_x_5_mm_silicon_labs_cp2102n_a01_gqfn28r) |

<a name="circuit-12"></a>
### GPIO header · U2 · 44 pads

| Circuit and taxonomy | Components |
|---|---|
| [B21 · GPIO header · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [esp32](../../navigation/functional_block/connector/header/esp32/README.md) / [example_0001](../functional_block_connector_header_esp32/example/example_0001/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | U2 ESP32-S3-DevKitC (unmatched) |

<a name="circuit-13"></a>
### Switch · 2 × SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0436](../functional_block_input_switch/example/example_0436/README.md) | [SW1 SW_Push](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) |
| [B23 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0437](../functional_block_input_switch/example/example_0437/README.md) | [SW2 SW_Push](https://oom.lt/electronic_switch_tactile_surface_mount_xunpu_ts_1088_ar02016) |

<a name="circuit-14"></a>
### VBUS rail bypass · 100n · 1u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · VBUS rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0880](../functional_block_power_supply_bypass/example/example_0880/README.md) | [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · VBUS rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0881](../functional_block_power_supply_bypass/example/example_0881/README.md) | [C1 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-15"></a>
### +3.3V rail bypass · 100n · 22u

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · +3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0874](../functional_block_power_supply_bypass/example/example_0874/README.md) | [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · +3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b2b6b3&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0882](../functional_block_power_supply_bypass/example/example_0882/README.md) | [C10 22u](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_22_micro_farad_10_volt) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

USB-C shield S1 has a direct ground wire and four grounded lands per port. The XML export omits its net. J1 serves U3 serial. J2 reaches U1 USB2. Q1 and Q2 couple boot and enable controls to serial handshakes. U2 carries breakout rows.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 211 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B21) | DevKitC expansion | GPIO43 and GPIO44 share U3 serial. USB2 shares J2. GPIO0 and EN reach boot and reset circuitry. Verify VBUS. |
<!-- catalogue-blocks:end -->
