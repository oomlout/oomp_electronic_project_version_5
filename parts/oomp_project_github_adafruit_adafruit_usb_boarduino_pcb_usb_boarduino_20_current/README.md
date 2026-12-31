# usbboarduino20

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 27 eligible references (74.1%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 34 footprints. The last render placed 13 component models. Check model coverage for D2, RX0, C6, IC1, S1, D1, C5, JP3, X1, C2, IC2, L1, TX0, USB0.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0805_15_pico_farad`](https://oom.lt/electronic_capacitor_0805_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2, RX0, TX0 | 3 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JA1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JD1, JD2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R5, R6 | 5 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| S1 | 1 | [`electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w`](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) | EVQ-Q2 contact map consistent, minimum met geometry. Representative family only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 100/6VuF | B_3528-21R | Component family was inferred, but package size was not. |
| IC1 | ATMEGA168P | DIL28_3 | No supported OOMP component family could be inferred. |
| IC2 | FT232R | TSSOP28 | No supported OOMP component family could be inferred. |
| JP3 | PINHD-2X3 | 2X03 | No supported OOMP component family could be inferred. |
| L1 | PTC1206 | 1206 | No supported OOMP component family could be inferred. |
| USB0 | USBMINIB | USB-MINIB | No supported OOMP component family could be inferred. |
| X1 | XTALNX5032 | NX5032 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **313 DRC violations** (37 errors and 276 warnings) and **22 unconnected items**. 14 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_USB_Boarduino_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_usb_boarduino_pcb_usb_boarduino_20_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [avr](../../navigation/board_pattern/mcu/avr/README.md) / [example_0003](../board_pattern_mcu_avr/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="USB Boarduino 2.0 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0012/README.md) · [UART](../interface_digital_uart/example/example_0020/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0030/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0036/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0013/README.md) |

[Reset](#circuit-1) | [Crystal](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Microcontroller](#circuit-5) | [Series resistor](#circuit-6) | [Usb uart](#circuit-7) | [Strap](#circuit-8) | [Power and data header](#circuit-9) | [Data only header](#circuit-10) | [UART header](#circuit-11) | [SPI header](#circuit-12) | [USB](#circuit-13) | [+5V rail bypass](#circuit-14) | [3V rail bypass](#circuit-15) | [VCC rail bypass](#circuit-16) | [Isp](#circuit-17) | [Overcurrent](#circuit-18)

<a name="circuit-1"></a>
### Reset · S1 · EVQQ2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0005](../functional_block_programming_reset/example/example_0005/README.md) | [S1 EVQQ2](https://oom.lt/electronic_switch_tactile_surface_mount_panasonic_evq_q2k02w) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Crystal · X1 · XTALNX5032

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Crystal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0005](../functional_block_clock_crystal/example/example_0005/README.md) | X1 XTALNX5032 (unmatched) · [C5 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) · [C6 15pF](https://oom.lt/electronic_capacitor_0805_15_pico_farad) |

<a name="circuit-3"></a>
### Activity · 3 × Green

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0011](../functional_block_indicator_activity/example/example_0011/README.md) | [D2 Green](https://oom.lt/electronic_led_0805_green) · [R3 1.0 K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B4 · Activity · RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0012](../functional_block_indicator_activity/example/example_0012/README.md) | [RX0 Green](https://oom.lt/electronic_led_0805_green) · [R6 1.0 K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B5 · Activity · TX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0013](../functional_block_indicator_activity/example/example_0013/README.md) | [TX0 Green](https://oom.lt/electronic_led_0805_green) · [R5 1.0 K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-4"></a>
### Indicator · D1 · LEDCHIPLED_0805

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0003](../functional_block_indicator_status_power/example/example_0003/README.md) | [D1 LEDCHIPLED_0805](https://oom.lt/electronic_led_0805) · [R2 1.0 K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-5"></a>
### Microcontroller · IC1 · ATMEGA168P

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microcontroller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [example_0001](../functional_block_controller_microcontroller_atmega168/example/example_0001/README.md) | IC1 ATMEGA168P (unmatched) |

<a name="circuit-6"></a>
### Series resistor · R4 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [example_0002](../functional_block_analog_series_resistor/example/example_0002/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-7"></a>
### Usb uart · IC2 · FT232R

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Usb uart · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0001](../functional_block_communication_usb_uart_ft232/example/example_0001/README.md) | IC2 FT232R (unmatched) |

<a name="circuit-8"></a>
### Strap · SJ1 · SOLDERJUMPERREFLOW

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0007](../functional_block_configuration_strap/example/example_0007/README.md) | SJ1 SOLDERJUMPERREFLOW (unmatched) |

<a name="circuit-9"></a>
### Power and data header · JP4 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power and data header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0043](../functional_block_connector_header/example/example_0043/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP4 PINHD-1X4CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-10"></a>
### Data only header · JA1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · JA1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0044](../functional_block_connector_header/example/example_0044/README.md)<br>JA1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JA1 PINHD-1X6CB](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### UART header · JD1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · UART header · JD1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0045](../functional_block_connector_header/example/example_0045/README.md)<br>JD1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JD1 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-12"></a>
### SPI header · JD2 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · SPI header · JD2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0046](../functional_block_connector_header/example/example_0046/README.md)<br>JD2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JD2 PINHD-1X8CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-13"></a>
### USB · USB0 · USBMINIB

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · USB0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0004](../functional_block_connector_usb/example/example_0004/README.md) | USB0 USBMINIB (unmatched) |

<a name="circuit-14"></a>
### +5V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · +5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0468](../functional_block_power_supply_bypass/example/example_0468/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-15"></a>
### 3V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0029](../functional_block_power_supply_bypass/example/example_0029/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-16"></a>
### VCC rail bypass · C2 · 100/6VuF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0030](../functional_block_power_supply_bypass/example/example_0030/README.md) | C2 100/6VuF (unmatched) |

<a name="circuit-17"></a>
### Isp · JP3 · PINHD-2X3

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Isp · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [example_0001](../functional_block_programming_isp/example/example_0001/README.md) | JP3 PINHD-2X3 (unmatched) |

<a name="circuit-18"></a>
### Overcurrent · L1 · PTC1206

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Overcurrent · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0a443d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0001](../functional_block_protection_overcurrent/example/example_0001/README.md) | L1 PTC1206 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JD1 takes serial and digital I/O, JD2 exposes SPI and JA1 the analog inputs. JP3 provides ISP. FT232R DTR pulses RST via C4. SJ1 links +5V and VCC. The L1 value is PTC1206.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 133 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Control and status | Use the control or status pins · Exposes 3V, GND, RST, VCC · connects to S1 EVQQ2 / C4 0.1uF |
| [JA1](oomp_normalized/presentation/functional_blocks.html#B12) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [JD1](oomp_normalized/presentation/functional_blocks.html#B13) | UART serial | Connect serial transmit and receive lines · Exposes DIGITAL2, DIGITAL3, DIGITAL4, DIGITAL5, DIGITAL6, DIGITAL7, RXD and more · connects to IC1 ATMEGA168P / IC2 FT232R |
| [JD2](oomp_normalized/presentation/functional_blocks.html#B14) | SPI access | Access the synchronous serial bus · Exposes AREF, DIGITAL8, DIGITAL9, DIGITAL10, GND, MISO, MOSI and more · connects to IC1 ATMEGA168P / JP3 PINHD-2X3 |
<!-- catalogue-blocks:end -->
