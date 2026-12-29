# Hardware/FTDI Basic-3.3V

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

OOMP matched **8 of 10 eligible references (80.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel`](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M06SMD-FEMALE-V2 | 1X06-SMD-FEMALE-V2 | PCB pad count or mounting type conflicts with the inferred part. |
| X2 | USB-SMD-NS | USB-MINIB-NOSTOP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FTDI_Basic_Breakout-3.3V)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ftdi_basic_breakout_3_3_v_ftdi_basic_3_3_v_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0003](../board_pattern_interface_usb_uart/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="FTDI Basic 3.3 V modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0239/README.md) · [USB data](../interface_digital_usb/example/example_0163/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0127/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0350/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0393/README.md) |

[Activity](#circuit-1) | [Usb uart](#circuit-2) | [Supply select](#circuit-3) | [UART header](#circuit-4) | [USB](#circuit-5) | [3.3V rail bypass](#circuit-6) | [5V rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Activity · Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0608](../functional_block_indicator_activity/example/example_0608/README.md) | [LED2 Green](https://oom.lt/electronic_led_0603_green) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0609](../functional_block_indicator_activity/example/example_0609/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Usb uart · U1 · FT232RLSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0013](../functional_block_communication_usb_uart_ft232/example/example_0013/README.md) | [U1 FT232RLSSOP](https://oom.lt/electronic_ic_interface_usb_to_uart_ssop_28_ftdi_ft232rl_reel) |

<a name="circuit-3"></a>
### Supply select · SJ2 · SOLDERJUMPER_2WAYS

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply select · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [default_3_3v](../../navigation/functional_block/configuration/supply_select/default_3_3v/README.md) / [example_0001](../functional_block_configuration_supply_select_default_3_3v/example/example_0001/README.md) | SJ2 SOLDERJUMPER_2WAYS (unmatched) |

<a name="circuit-4"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2066](../functional_block_connector_header/example/example_2066/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 M06SMD-FEMALE-V2 (unmatched) |

<a name="circuit-5"></a>
### USB · X2 · USB-SMD-NS

| Circuit and taxonomy | Components |
|---|---|
| [B6 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0272](../functional_block_connector_usb/example/example_0272/README.md) | X2 USB-SMD-NS (unmatched) |

<a name="circuit-6"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1144](../functional_block_power_supply_bypass/example/example_1144/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### 5V rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · 5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1145](../functional_block_power_supply_bypass/example/example_1145/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · 5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=701cca&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1146](../functional_block_power_supply_bypass/example/example_1146/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ2 feeds JP1 POWER and VCCIO. Schematic default 3.3V. Assembly unknown. TXD and RXD reach TXO and RXI.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
