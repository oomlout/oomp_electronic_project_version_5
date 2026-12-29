# Hardware/SparkFun_USB_RS485_Converter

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

OOMP matched **18 of 24 eligible references (75.0%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP6, JP7, JP8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5, JP12 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2, LED3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | 500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| JP2 | M03SCREW | SCREWTERMINAL-3.5MM-3 | No supported OOMP component family could be inferred. |
| JP4 | RJ45-8PTH | RJ45-8 | No supported OOMP component family could be inferred. |
| U1 | FT232R | SSOP28DB | No supported OOMP component family could be inferred. |
| U2 | RS485 | SO08 | No supported OOMP component family could be inferred. |
| X2 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/USB_RS-485_Converter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_usb_rs_485_converter_spark_fun_usb_rs485_converter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_bridge](../../navigation/board_pattern/interface/usb_bridge/README.md) / [example_0003](../board_pattern_interface_usb_bridge/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun USB RS485 Converter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0256/README.md) · [USB data](../interface_digital_usb/example/example_0176/README.md) · [RS-485](../interface_industrial_rs485/example/example_0002/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0136/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0394/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0440/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0451/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Rs485](#circuit-2) | [Rs485](#circuit-3) | [Usb uart](#circuit-4) | [Strap](#circuit-5) | [RS-485 header](#circuit-6) | [UART header](#circuit-7) | [Header](#circuit-8) | [Modular](#circuit-9) | [Terminal](#circuit-10) | [USB](#circuit-11) | [3.3V rail bypass](#circuit-12) | [VCC rail bypass](#circuit-13) | [Overcurrent](#circuit-14)

<a name="circuit-1"></a>
### Activity · 2 × Green · Red

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0644](../functional_block_indicator_activity/example/example_0644/README.md) | [LED2 Green](https://oom.lt/electronic_led_0603_green) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B2 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0645](../functional_block_indicator_activity/example/example_0645/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0646](../functional_block_indicator_activity/example/example_0646/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-2"></a>
### Rs485 · R4 · 220

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rs485 · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [termination](../../navigation/functional_block/communication/rs485/termination/README.md) / [example_0002](../functional_block_communication_rs485_termination/example/example_0002/README.md) | [R4 220](https://oom.lt/electronic_resistor_0402_220_ohm) |

<a name="circuit-3"></a>
### Rs485 · U2 · RS485

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rs485 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [transceiver](../../navigation/functional_block/communication/rs485/transceiver/README.md) / [example_0002](../functional_block_communication_rs485_transceiver/example/example_0002/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND (inferred, 2.46 mm) | U2 RS485 (unmatched) |
| [B16 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-4"></a>
### Usb uart · U1 · FT232R

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Usb uart · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0014](../functional_block_communication_usb_uart_ft232/example/example_0014/README.md) | U1 FT232R (unmatched) |

<a name="circuit-5"></a>
### Strap · SJ2 · SOLDERJUMPERNC2

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0767](../functional_block_configuration_strap/example/example_0767/README.md) | SJ2 SOLDERJUMPERNC2 (unmatched) |

<a name="circuit-6"></a>
### RS-485 header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · RS-485 header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2160](../functional_block_connector_header/example/example_2160/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rs485](../../navigation/functional_block/connector/rs485/README.md) / [header](../../navigation/functional_block/connector/rs485/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/rs485/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-7"></a>
### UART header · JP5 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · UART header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2162](../functional_block_connector_header/example/example_2162/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP5 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Header · JP12 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2161](../functional_block_connector_header/example/example_2161/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP12 Unused Pins](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-9"></a>
### Modular · JP4 · RJ45-8PTH

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Modular · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0024](../functional_block_connector_modular/example/example_0024/README.md) | JP4 RJ45-8PTH (unmatched) |

<a name="circuit-10"></a>
### Terminal · JP2 · M03SCREW

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0213](../functional_block_connector_terminal/example/example_0213/README.md) | JP2 M03SCREW (unmatched) |

<a name="circuit-11"></a>
### USB · X2 · USBSMD

| Circuit and taxonomy | Components |
|---|---|
| [B13 · USB · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0281](../functional_block_connector_usb/example/example_0281/README.md) | X2 USBSMD (unmatched) |

<a name="circuit-12"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-13"></a>
### VCC rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-14"></a>
### Overcurrent · F1 · 500mA

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b2ba0&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0047](../functional_block_protection_overcurrent/example/example_0047/README.md) | F1 500mA (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 TX-O goes to U2 DI. RO returns to RX-I. TXDEN controls DE and active-low RE together. R4 spans A and B at 220 ohms.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 86 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
