# Hardware/RFID_USB_Reader-v18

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_470_nano_farad`](https://oom.lt/electronic_capacitor_0603_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_180_ohm`](https://oom.lt/electronic_resistor_0603_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R10 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4, U$5, U$6, U$7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J10 | USB_C2-LAYER | USB-C-16P | Component family was inferred, but package size was not. |
| Q1 | 600mA/40V | SOT23-3 | Component family was inferred, but package size was not. |
| SG1 | BUZZER-SMD | BUZZER-CCV | No supported OOMP component family could be inferred. |
| U1 | ID-12/20SMD | ID-12_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RFID_USB_Reader)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rfid_usb_reader_rfid_usb_reader_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [rfid_reader](../../navigation/board_pattern/radio/rfid_reader/README.md) / [example_0001](../board_pattern_radio_rfid_reader/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RFID USB Reader modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0212/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0246/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0250/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Buzzer](#circuit-1) | [Activity](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Rfid](#circuit-5) | [Usb uart](#circuit-6) | [UART header](#circuit-7) | [USB](#circuit-8) | [VCC rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Buzzer · SG1 · BUZZER-SMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Buzzer · SG1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0011](../functional_block_audio_buzzer/example/example_0011/README.md) | SG1 BUZZER-SMD (unmatched) · Q1 600mA/40V (unmatched) · [R2 180](https://oom.lt/electronic_resistor_0603_180_ohm) · BUZZ0 buzz (unmatched) |

<a name="circuit-2"></a>
### Activity · LED1 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0508](../functional_block_indicator_activity/example/example_0508/README.md) | [LED1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-3"></a>
### Capacitor · C4 · 10nF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1013](../functional_block_analog_capacitor/example/example_1013/README.md) | [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-4"></a>
### Rail bias · 2 × 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1201](../functional_block_analog_rail_bias/example/example_1201/README.md) | [R10 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B5 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1202](../functional_block_analog_rail_bias/example/example_1202/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-5"></a>
### Rfid · U1 · ID-12/20SMD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rfid · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [id12_20](../../navigation/functional_block/communication/rfid/id12_20/README.md) / [example_0001](../functional_block_communication_rfid_id12_20/example/example_0001/README.md) | U1 ID-12/20SMD (unmatched) |

<a name="circuit-6"></a>
### Usb uart · U5 · CH340C

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Usb uart · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0017](../functional_block_communication_usb_uart_ch340/example/example_0017/README.md)<br>↳ Local bypass · C6 10uF · VCC to GND (inferred, 2.73 mm) | [U5 CH340C](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) |
| [B10 · Local bypass for U5 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1054](../functional_block_power_supply_bypass/example/example_1054/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-7"></a>
### UART header · J1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · UART header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1751](../functional_block_connector_header/example/example_1751/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J1 CONN_07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-8"></a>
### USB · J10 · USB_C2-LAYER

| Circuit and taxonomy | Components |
|---|---|
| [B9 · USB · J10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0242](../functional_block_connector_usb/example/example_0242/README.md) | J10 USB_C2-LAYER (unmatched) |

<a name="circuit-9"></a>
### VCC rail bypass · 2.2uF · 470nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1055](../functional_block_power_supply_bypass/example/example_1055/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B12 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1056](../functional_block_power_supply_bypass/example/example_1056/README.md) | [C5 470nF](https://oom.lt/electronic_capacitor_0603_470_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 DATA drives U5 RXI via TX-O. U5 has no TX return on that path. U1 LED drives Q1 via R2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
