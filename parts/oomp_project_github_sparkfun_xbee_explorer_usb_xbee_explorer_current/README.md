# Hardware/XBee-Explorer

[Functional blocks](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/functional_blocks.html) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **23 of 27 eligible references (85.2%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_47_pico_farad`](https://oom.lt/electronic_capacitor_0603_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0603_27_ohm`](https://oom.lt/electronic_resistor_0603_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6, R8 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r`](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$5, U$9, U$10, U$11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U2 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| U3 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee_Explorer_USB)

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [xbee](../../navigation/board_pattern/radio/xbee/README.md) / [example_0003](../board_pattern_radio_xbee/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="XBee Explorer USB modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0551/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0614/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0617/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0412/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0542/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0217/README.md) |

[Mini-B](#circuit-1) | [Usb filter](#circuit-2) | [Usb uart](#circuit-3) | [Radio](#circuit-4) | [Linear regulator](#circuit-5) | [Indicators](#circuit-6) | [Control links](#circuit-7) | [GPIO header](#circuit-8)

<a name="circuit-1"></a>
### Mini-B · X1 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mini-B · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [mini_b](../../navigation/functional_block/connector/usb/mini_b/README.md) / [example_0001](../functional_block_connector_usb_mini_b/example/example_0001/README.md) | X1 USBSMD (unmatched) |

<a name="circuit-2"></a>
### Usb filter · R5 · 27

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb filter · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_filter](../../navigation/functional_block/communication/usb_filter/README.md) / [dual_rc](../../navigation/functional_block/communication/usb_filter/dual_rc/README.md) / [example_0001](../functional_block_communication_usb_filter_dual_rc/example/example_0001/README.md) | [R5 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C3 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) · [R2 27](https://oom.lt/electronic_resistor_0603_27_ohm) · [C4 47pF](https://oom.lt/electronic_capacitor_0603_47_pico_farad) |

<a name="circuit-3"></a>
### Usb uart · U4 · FT231XS

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Usb uart · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft231xs](../../navigation/functional_block/communication/usb_uart/ft231xs/README.md) / [example_0001](../functional_block_communication_usb_uart_ft231xs/example/example_0001/README.md)<br>↳ Local bypass · C5 0.1uF · 5V to GND<br>↳ Local bypass · C6 0.1uF · 3V-INT to GND | [U4 FT231XS](https://oom.lt/electronic_ic_interface_usb_uart_full_handshake_ssop_20_ftdi_ft231xs_r) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Radio · U2 · XBEE-1B3

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Radio · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [xbee](../../navigation/functional_block/communication/radio/xbee/README.md) / [example_0002](../functional_block_communication_radio_xbee/example/example_0002/README.md) | U2 XBEE-1B3 (unmatched) · S2 Reset (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U3 · MIC5219 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_3_3_volt_mic5219/example/example_0001/README.md)<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C7 0.1uF · 3.3V to GND | U3 MIC5219 3.3V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Indicators · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicators · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [xbee](../../navigation/functional_block/indicator/status/xbee/README.md) / [example_0002](../functional_block_indicator_status_xbee/example/example_0002/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D2 RED](https://oom.lt/electronic_led_0603_red) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) · SJ1 RSSI_LED_EN (unmatched) |

<a name="circuit-7"></a>
### Control links · SJ2 · CTS_EN

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Control links · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [xbee](../../navigation/functional_block/communication/handshake/xbee/README.md) / [example_0002](../functional_block_communication_handshake_xbee/example/example_0002/README.md) | SJ2 CTS_EN (unmatched) · SJ3 RTS_EN (unmatched) · SJ4 DTR (unmatched) |

<a name="circuit-8"></a>
### GPIO header · JP5 · 11 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · GPIO header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab2406&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [xbee](../../navigation/functional_block/connector/header/xbee/README.md) / [example_0006](../functional_block_connector_header_xbee/example/example_0006/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP5 M111X11_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) · [JP6 M111X11_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |
<!-- square:end -->
