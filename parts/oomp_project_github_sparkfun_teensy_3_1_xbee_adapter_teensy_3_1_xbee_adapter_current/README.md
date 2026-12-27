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

OOMP matched **17 of 21 eligible references (81.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4, LED5 | 3 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | TEENSY-3.1NOSILK | TEENSY-3.1_NOSILK | No supported OOMP component family could be inferred. |
| JP9 | CONN-09042 | XBEE-SMD | Component family was inferred, but package size was not. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Teensy_3_1_XBee_Adapter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_3_1_xbee_adapter_teensy_3_1_xbee_adapter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [teensy](../../navigation/board_pattern/host_shield/teensy/README.md) / [xbee](../../navigation/board_pattern/host_shield/teensy/xbee/README.md) / [sparkfun](../../navigation/board_pattern/host_shield/teensy/xbee/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Teensy 3 1 XBee Adapter modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Serial routing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [selector](../../navigation/functional_block/communication/uart/selector/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/selector/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/communication/uart/selector/sparkfun/spar_499383/README.md) | S2 DPDT (unmatched) · SJ1 D_TX (unmatched) · SJ3 D_RX (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/indicator/activity/sparkfun/spar_499383/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_499383_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_499383_b3/README.md) | [LED4 Green](https://oom.lt/electronic_led_0603_green) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_499383_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_499383_b4/README.md) | [LED5 Green](https://oom.lt/electronic_led_0603_green) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_499383_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_499383_b5/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_499383_b6](../../navigation/functional_block/indicator/activity/sparkfun/spar_499383_b6/README.md) | [LED2 Red](https://oom.lt/electronic_led_0603_red) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/configuration/strap/sparkfun/spar_499383/README.md) | SJ5 EXT_JPR (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/connector/contact/sparkfun/spar_499383/README.md) | JP4 DNP (unmatched) |
| [B9 · Analog signals](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/connector/header/sparkfun/spar_499383/README.md) | JP5 DNP (unmatched) |
| [B10 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383_b10](../../navigation/functional_block/connector/header/sparkfun/spar_499383_b10/README.md) | JP6 DNP (unmatched) |
| [B11 · External radio supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383_b11](../../navigation/functional_block/connector/header/sparkfun/spar_499383_b11/README.md) | JP8 DNP (unmatched) |
| [B12 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383_b12](../../navigation/functional_block/connector/header/sparkfun/spar_499383_b12/README.md) | [JP7 DNP\](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) |
| [B13 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383_b13](../../navigation/functional_block/connector/header/sparkfun/spar_499383_b13/README.md) | [JP2 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B14 · XBee digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_499383_b14](../../navigation/functional_block/connector/header/sparkfun/spar_499383_b14/README.md) | [JP3 M10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B15 · Teensy](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [teensy](../../navigation/functional_block/connector/host/teensy/README.md) / [sparkfun](../../navigation/functional_block/connector/host/teensy/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/connector/host/teensy/sparkfun/spar_499383/README.md) | JP1 TEENSY-3.1NOSILK (unmatched) |
| [B16 · Xbee](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [xbee](../../navigation/functional_block/connector/xbee/README.md) / [sparkfun](../../navigation/functional_block/connector/xbee/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/connector/xbee/sparkfun/spar_499383/README.md) | JP9 CONN-09042 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/power_supply/rail_selector/sparkfun/spar_499383/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=499383&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_499383](../../navigation/functional_block/programming/reset/sparkfun/spar_499383/README.md) | S3 Reset (unmatched) |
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
