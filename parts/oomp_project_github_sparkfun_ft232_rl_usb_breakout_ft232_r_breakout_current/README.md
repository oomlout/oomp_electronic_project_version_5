# Hardware/FT232R-Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **10 of 14 eligible references (71.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 20 footprints. The last render placed 9 component models. Check model coverage for U1, JP7, F1, C5, S1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| JP7 | USB_MICROB_PLUGCONN-11752 | USB-B-MICRO-SMD_V03 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDTSMD | AYZ0202 | check pole mapping |
| U1 | FT232R | SSOP28DB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/FT232RL_USB_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0015](../board_pattern_interface_usb_uart/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="FT232 R Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0147/README.md) · [USB data](../interface_digital_usb/example/example_0103/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0214/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0248/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0253/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Usb uart](#circuit-2) | [UART header](#circuit-3) | [Power and data header](#circuit-4) | [USB](#circuit-5) | [Switch](#circuit-6) | [3.3V rail bypass](#circuit-7) | [VCC rail bypass](#circuit-8) | [Overcurrent](#circuit-9)

<a name="circuit-1"></a>
### Activity · Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0509](../functional_block_indicator_activity/example/example_0509/README.md) | [LED2 Green](https://oom.lt/electronic_led_0603_green) · [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0510](../functional_block_indicator_activity/example/example_0510/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-2"></a>
### Usb uart · U1 · FT232R

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0007](../functional_block_communication_usb_uart_ft232/example/example_0007/README.md)<br>↳ Local bypass · C2 0.1uF · VCC to GND (inferred, 2.74 mm) | U1 FT232R (unmatched) |
| [B10 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### UART header · 4 pads · 2.54 mm · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · UART header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1752](../functional_block_connector_header/example/example_1752/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · UART header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1754](../functional_block_connector_header/example/example_1754/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP2 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-4"></a>
### Power and data header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1753](../functional_block_connector_header/example/example_1753/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-5"></a>
### USB · JP7 · USB_MICROB_PLUGCONN-11752

| Circuit and taxonomy | Components |
|---|---|
| [B7 · USB · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0243](../functional_block_connector_usb/example/example_0243/README.md) | JP7 USB_MICROB_PLUGCONN-11752 (unmatched) |

<a name="circuit-6"></a>
### Switch · S1 · SWITCH-SPDTSMD

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0512](../functional_block_input_switch/example/example_0512/README.md) | [S1 SWITCH-SPDTSMD](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-7"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### VCC rail bypass · C5 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1248](../functional_block_power_supply_bypass/example/example_1248/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-9"></a>
### Overcurrent · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44e0a0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0035](../functional_block_protection_overcurrent/example/example_0035/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP3 exposes TXD and RXD. S1 selects VCCIO between 3.3V and VCC. F1 sits between JP7 and VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
