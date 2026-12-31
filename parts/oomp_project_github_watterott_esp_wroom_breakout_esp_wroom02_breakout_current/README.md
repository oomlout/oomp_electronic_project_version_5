# ESP-WROOM02-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **26 of 38 eligible references (68.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C6 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_1206_47_micro_farad`](https://oom.lt/electronic_capacitor_1206_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5, R7, R9, R10, R11 | 6 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R12, R13, R14 | 6 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RU0 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RX0, TX0 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT0 | SW-TACTILE-PTS840P | PTS840P | No supported OOMP component family could be inferred. |
| C9 | nc | C1206 | The component value could not be normalized into an OOMP ID. |
| D1 | 10V/1A | SMA_DO214AC | Component family was inferred, but package size was not. |
| D2 | D_ESD5V3U2U-03F | SOT723 | Component family was inferred, but package size was not. |
| ESP8266 | ESP-WROOM02 | ESP-WROOM02 | No supported OOMP component family could be inferred. |
| IC1 | CP2102N-QFN24 | QFN24-PAD | No supported OOMP component family could be inferred. |
| IC2 | VREG-TS1117CW-3V3 | SOT223 | No supported OOMP component family could be inferred. |
| J1 | MA10-1 | MA10-1 | No supported OOMP component family could be inferred. |
| J2 | MA10-1 | MA10-1 | No supported OOMP component family could be inferred. |
| RST0 | SW-TACTILE-PTS840P | PTS840P | PCB pad count or mounting type conflicts with the inferred part. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| USB0 | USB-MICROB-2 | USB-MICROB-10118194 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/ESP-WROOM-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp8266](../../navigation/board_pattern/mcu/esp8266/README.md) / [example_0007](../board_pattern_mcu_esp8266/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP-WROOM02-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0543/README.md) · [USB data](../interface_digital_usb/example/example_0373/README.md) |
| [Component role](../component_role/README.md) | [USB data-line protection device](../component_role_connector_usb_data_line_protection/example/example_0021/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0285/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0588/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0942/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0641/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0837/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0375/README.md) |

[ESP-WROOM02](#circuit-1) | [USB input](#circuit-2) | [3.3 V regulator](#circuit-3) | [CP2102N bridge](#circuit-4) | [Reset and boot selection](#circuit-5) | [Power and serial activity](#circuit-6) | [GPIO headers](#circuit-7)

<a name="circuit-1"></a>
### ESP-WROOM02 · ESP8266 · ESP-WROOM02

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ESP-WROOM02 · ESP8266](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp8266](../../navigation/functional_block/controller/microcontroller/esp8266/README.md) / [example_0008](../functional_block_controller_microcontroller_esp8266/example/example_0008/README.md) | ESP8266 ESP-WROOM02 (unmatched) · [R9 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R10 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R11 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### USB input · USB0 · USB-MICROB-2

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB input · USB0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [micro_b](../../navigation/functional_block/connector/usb/micro_b/README.md) / [example_0005](../functional_block_connector_usb_micro_b/example/example_0005/README.md) | USB0 USB-MICROB-2 (unmatched) · [RU0 0](https://oom.lt/electronic_resistor_0402_0_ohm) · D1 10V/1A (unmatched) · D2 D_ESD5V3U2U-03F (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### 3.3 V regulator · IC2 · VREG-TS1117CW-3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 3.3 V regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0152](../functional_block_power_supply_linear_regulator/example/example_0152/README.md)<br>↳ Input bypass · C7 47u · +5V to GND<br>↳ Output bypass · C6 100n · +3V3 to GND<br>↳ Output bypass · C8 47u · +3V3 to GND<br>↳ Output bypass · C9 nc · +3V3 to GND | IC2 VREG-TS1117CW-3V3 (unmatched) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 47u](https://oom.lt/electronic_capacitor_1206_47_micro_farad) · [C8 47u](https://oom.lt/electronic_capacitor_1206_47_micro_farad) · C9 nc (unmatched) |

<a name="circuit-4"></a>
### CP2102N bridge · IC1 · CP2102N-QFN24

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CP2102N bridge · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [example_0013](../functional_block_communication_usb_uart/example/example_0013/README.md)<br>↳ Local bypass · C4 100n · +3V3 to GND<br>↳ Local bypass · C5 4u7 · +3V3 to GND | IC1 CP2102N-QFN24 (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R12 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 4u7](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 4u7](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-5"></a>
### Reset and boot selection · T1 · BSS138PS

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Reset and boot selection · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0033](../functional_block_programming_boot/example/example_0033/README.md) | T1 BSS138PS (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R6 220](https://oom.lt/electronic_resistor_0402_220_ohm) · [R7 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R8 220](https://oom.lt/electronic_resistor_0402_220_ohm) · [R13 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R14 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · BOOT0 SW-TACTILE-PTS840P (unmatched) · RST0 SW-TACTILE-PTS840P (unmatched) |

<a name="circuit-6"></a>
### Power and serial activity · RX0 · red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and serial activity · RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0446](../functional_block_indicator_status/example/example_0446/README.md) | [RX0 red](https://oom.lt/electronic_led_0603_red) · [TX0 red](https://oom.lt/electronic_led_0603_red) · [PWR0 green](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-7"></a>
### GPIO headers · J1 · 10 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · GPIO headers · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0054](../functional_block_connector_header_power_data/example/example_0054/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J1 MA10-1 (unmatched) · J2 MA10-1 (unmatched) |

### Circuit diagrams

[ESP-WROOM02](oomp_normalized/presentation/modules/B1.svg) · [USB input](oomp_normalized/presentation/modules/B2.svg) · [3.3 V regulator](oomp_normalized/presentation/modules/B3.svg) · [CP2102N bridge](oomp_normalized/presentation/modules/B4.svg) · [Reset and boot selection](oomp_normalized/presentation/modules/B5.svg) · [Power and serial activity](oomp_normalized/presentation/modules/B6.svg) · [GPIO headers](oomp_normalized/presentation/modules/B7.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB data-line protection device](oomp_normalized/presentation/classifications/component_role_connector_usb_data_line_protection.svg) · [USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [Input bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_input_bypass_capacitor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Output bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_output_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 6b74a6b205](https://github.com/watterott/ESP-WROOM-Breakout/tree/6b74a6b2059dfe07ad7cffe218b56f6b72a37913) · [Source manifest](../../config/part_details/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 26 placements, 0 missing models and 0 placements to review. 12 footprints remain unmatched.

Original design from [watterott/ESP-WROOM-Breakout](https://github.com/watterott/ESP-WROOM-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ESP-WROOM02 exposes its I/O on two headers. A CP2102N provides a USB serial link and boot controls.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 151 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify boot straps, regulator loading and reset behaviour before use.
<!-- catalogue-blocks:end -->
