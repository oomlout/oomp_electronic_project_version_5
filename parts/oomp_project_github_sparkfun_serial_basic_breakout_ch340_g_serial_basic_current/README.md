# Hardware/Serial-Basic

[Functional blocks](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/functional_blocks.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | microB | USB-B-MICRO-SMD_V03 | No supported OOMP component family could be inferred. |
| J2 | M06SMD-FEMALE-V2 | 1X06-SMD-FEMALE-V2 | PCB pad count or mounting type conflicts with the inferred part. |
| U4 | 74LVC1G08SE | SOT353 | No supported OOMP component family could be inferred. |
| Y2 | 12MHz | CRYSTAL-SMD-3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Basic_Breakout-CH340G)

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0023](../board_pattern_interface_usb_uart/example/example_0023/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Serial Basic CH340G modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0453/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0718/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0798/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0492/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0785/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0526/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0692/README.md) |

[Micro-B](#circuit-1) | [Usb uart](#circuit-2) | [UART header](#circuit-3) | [Linear regulator](#circuit-4) | [Rail selector](#circuit-5) | [Activity](#circuit-6) | [Crystal](#circuit-7)

<a name="circuit-1"></a>
### Micro-B · J1 · microB

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Micro-B · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [micro_b](../../navigation/functional_block/connector/usb/micro_b/README.md) / [example_0001](../functional_block_connector_usb_micro_b/example/example_0001/README.md) | J1 microB (unmatched) |

<a name="circuit-2"></a>
### Usb uart · U2 · CH340G

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340g](../../navigation/functional_block/communication/usb_uart/ch340g/README.md) / [example_0001](../functional_block_communication_usb_uart_ch340g/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND | [U2 CH340G](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340g) · [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### UART header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · UART header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart_six](../../navigation/functional_block/connector/header/uart_six/README.md) / [example_0002](../functional_block_connector_header_uart_six/example/example_0002/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2  (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U1 · AP2112-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0003/README.md)<br>↳ Input bypass · C1 1.0uF · 5V to GND<br>↳ Output bypass · C2 1.0uF · 3.3V to GND | [U1 AP2112-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Rail selector · JP1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail selector · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [three_pad](../../navigation/functional_block/power_supply/rail_selector/three_pad/README.md) / [paste](../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/README.md) / [example_0001](../functional_block_power_supply_rail_selector_three_pad_paste/example/example_0001/README.md) | JP1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-6"></a>
### Activity · D1 · GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [dual](../../navigation/functional_block/indicator/activity/dual/README.md) / [buffered_rx](../../navigation/functional_block/indicator/activity/dual/buffered_rx/README.md) / [example_0001](../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [D2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · U4 74LVC1G08SE (unmatched) |

<a name="circuit-7"></a>
### Crystal · Y2 · 12MHz

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Crystal · Y2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [12_mhz](../../navigation/functional_block/clock/crystal/12_mhz/README.md) / [example_0001](../functional_block_clock_crystal_12_mhz/example/example_0001/README.md) | Y2 12MHz (unmatched) · [C4 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) · [C5 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |
<!-- square:end -->
