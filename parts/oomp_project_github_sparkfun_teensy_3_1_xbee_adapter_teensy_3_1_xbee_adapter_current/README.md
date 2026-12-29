# Hardware/Teensy_3_1 XBee _Adapter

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

OOMP matched **18 of 21 eligible references (85.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4, LED5 | 3 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| S2 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) | AYZ0202 contact map consistent, nominal geometry. Representative family only. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | TEENSY-3.1NOSILK | TEENSY-3.1_NOSILK | No supported OOMP component family could be inferred. |
| JP9 | CONN-09042 | XBEE-SMD | Component family was inferred, but package size was not. |
| S3 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Teensy_3_1_XBee_Adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [xbee](../../navigation/board_pattern/radio/xbee/README.md) / [example_0007](../board_pattern_radio_xbee/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Teensy 3 1 XBee Adapter modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0302/README.md) · [UART](../interface_digital_uart/example/example_0155/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0225/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0260/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0097/README.md) |

[Uart](#circuit-1) | [Activity](#circuit-2) | [Strap](#circuit-3) | [UART header](#circuit-4) | [Power and data header](#circuit-5) | [Return only header](#circuit-6) | [Power header](#circuit-7) | [I²C header](#circuit-8) | [Data only header](#circuit-9) | [GPIO header](#circuit-10) | [Teensy](#circuit-11) | [Xbee](#circuit-12) | [Rail selector](#circuit-13) | [Reset](#circuit-14)

<a name="circuit-1"></a>
### Uart · S2 · DPDT

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Uart · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [example_0005](../functional_block_communication_uart_selector/example/example_0005/README.md) | [S2 DPDT](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) · SJ1 D_TX (unmatched) · SJ3 D_RX (unmatched) |

<a name="circuit-2"></a>
### Activity · 3 × Green · 2 × Red

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0518](../functional_block_indicator_activity/example/example_0518/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0519](../functional_block_indicator_activity/example/example_0519/README.md) | [LED4 Green](https://oom.lt/electronic_led_0603_green) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0520](../functional_block_indicator_activity/example/example_0520/README.md) | [LED5 Green](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0521](../functional_block_indicator_activity/example/example_0521/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0522](../functional_block_indicator_activity/example/example_0522/README.md) | [LED2 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Strap · SJ5 · EXT_JPR

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0642](../functional_block_configuration_strap/example/example_0642/README.md) | SJ5 EXT_JPR (unmatched) |

<a name="circuit-4"></a>
### UART header · JP4 · 14 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0143](../functional_block_connector_contact/example/example_0143/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP4 DNP (unmatched) |

<a name="circuit-5"></a>
### Power and data header · JP5 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1779](../functional_block_connector_header/example/example_1779/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP5 DNP (unmatched) |

<a name="circuit-6"></a>
### Return only header · JP6 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Return only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1780](../functional_block_connector_header/example/example_1780/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | JP6 DNP (unmatched) |

<a name="circuit-7"></a>
### Power header · JP8 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Power header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1781](../functional_block_connector_header/example/example_1781/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP8 DNP (unmatched) |

<a name="circuit-8"></a>
### I²C header · JP7 · 18 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1782](../functional_block_connector_header/example/example_1782/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP7 DNP\](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |

<a name="circuit-9"></a>
### Data only header · JP2 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1783](../functional_block_connector_header/example/example_1783/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-10"></a>
### GPIO header · JP3 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1784](../functional_block_connector_header/example/example_1784/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-11"></a>
### Teensy · JP1 · TEENSY-3.1NOSILK

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Teensy · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [teensy](../../navigation/functional_block/connector/host/teensy/README.md) / [example_0001](../functional_block_connector_host_teensy/example/example_0001/README.md) | JP1 TEENSY-3.1NOSILK (unmatched) |

<a name="circuit-12"></a>
### Xbee · JP9 · CONN-09042

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Xbee · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [example_0002](../functional_block_connector_xbee/example/example_0002/README.md) | JP9 CONN-09042 (unmatched) |

<a name="circuit-13"></a>
### Rail selector · SJ4 · JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Rail selector · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [example_0009](../functional_block_power_supply_rail_selector/example/example_0009/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-14"></a>
### Reset · S3 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Reset · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0138](../functional_block_programming_reset/example/example_0138/README.md) | S3 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP4, JP5 and JP7 repeat Teensy contacts. JP2 and JP3 repeat XBee contacts. S2 selects UART or the A6/A7 link paths. SJ4 selects radio power and SJ5 connects EXT_3.3V to VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 156 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | UART serial | Connect serial transmit and receive lines · Exposes 2, 3, 4, 5, 6, 7/RX3, 8/TX3 and more · connects to JP1 TEENSY-3.1NOSILK / S2 DPDT |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Analog signals | Measure or supply an analog signal · Exposes 3.3V, A14/DAC, GND, PROG, VBAT · connects to JP1 TEENSY-3.1NOSILK |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Ground access | Connect the common return · Exposes GND |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | External radio supply | EXT_3.3V and ground provide the alternative rail for SJ4. SJ5 links that rail to VIN. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B12) | I²C access | Connect a controller to the clock and data pair · Exposes 3V, 13/SCK, A0/14, A1/15, A2/16, A3/17, A4/18/SDA0 and more · connects to JP1 TEENSY-3.1NOSILK / SJ3 D_RX |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Control and status | Use the control or status pins · Exposes DIO11, DIO12, DTR, GND, IN, OUT, RES and more · connects to JP9 CONN-09042 / S2 DPDT |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B14) | XBee digital I/O | DIO0 to DIO5, DIO9, CTS, RTS and RES2 repeat JP9 contacts. |
<!-- catalogue-blocks:end -->
