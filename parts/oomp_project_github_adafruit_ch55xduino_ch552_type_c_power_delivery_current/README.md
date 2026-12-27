# pcb/powerDeliveryBoard/CH552_typeC_Power_Delivery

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

OOMP matched **16 of 29 eligible references (55.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D2 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D3 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D4 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D5 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D6 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D7 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| D8 | DIODE-SOD123 | SOD123 | Component family was inferred, but package size was not. |
| J3 | 629722000214 | 629722000214 | No supported OOMP component family could be inferred. |
| R4 | 14.7K | R0805 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| U1 | MCP1703CB | SOT23 | No supported OOMP component family could be inferred. |
| U2 | CH552G | MY_IC_SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch552_type_c_power_delivery_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb_c](../../navigation/board_pattern/mcu_breakout/usb_c/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/usb_c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="CH552 type C Power Delivery modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Connector](#connector-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · D+ control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/input/switch/adafruit/adaf_bd018a/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CC1 network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_bias](../../navigation/functional_block/communication/usb/cc_bias/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_bias/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/communication/usb/cc_bias/adafruit/adaf_52a5d4/README.md) | D1 DIODE-SOD123 (unmatched) · [R6 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · D2 DIODE-SOD123 (unmatched) · D3 DIODE-SOD123 (unmatched) · D4 DIODE-SOD123 (unmatched) |
| [B3 · CC2 network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_bias](../../navigation/functional_block/communication/usb/cc_bias/README.md) / [adafruit](../../navigation/functional_block/communication/usb/cc_bias/adafruit/README.md) / [adaf_52a5d4_b3](../../navigation/functional_block/communication/usb/cc_bias/adafruit/adaf_52a5d4_b3/README.md) | D6 DIODE-SOD123 (unmatched) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · D5 DIODE-SOD123 (unmatched) · D7 DIODE-SOD123 (unmatched) · D8 DIODE-SOD123 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · P3.2 divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_divider](../../navigation/functional_block/power_supply/voltage_divider/README.md) / [adafruit](../../navigation/functional_block/power_supply/voltage_divider/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/power_supply/voltage_divider/adafruit/adaf_52a5d4/README.md) | [R4 14.7K](https://oom.lt/electronic_resistor_0805_14700_ohm) (candidate) · [R5 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |
| [B8 · MCP1703CB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1703](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/adafruit/adaf_52a5d4/README.md) | U1 MCP1703CB (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_52a5d4/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_1846ab_b1](../../navigation/functional_block/indicator/activity/adafruit/adaf_1846ab_b1/README.md) | [LED2 P3.3](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/indicator/status/power/adafruit/adaf_bd018a/README.md) | [LED1 PWR](https://oom.lt/electronic_led_0805) · [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · CH552G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552g](../../navigation/functional_block/controller/microcontroller/ch552g/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/ch552g/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/controller/microcontroller/ch552g/adafruit/adaf_52a5d4/README.md) | U2 CH552G (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a_b8](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a_b8/README.md) | [J1 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B12 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_52a5d4](../../navigation/functional_block/connector/header/adafruit/adaf_52a5d4/README.md) | [J2 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B13 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52a5d4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/usb/adafruit/adaf_bd018a/README.md) | J3 629722000214 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3 CC1 and CC2 reach P1.4 and P1.5. S1 can bias D+ through R1. J4 and J5 expose VUSB ahead of U1. P3.6 and P3.7 reach D+ and D-. LED2 reports P3.3. The two diode chains meet at P3.4. Firmware and PD negotiation unknown. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 101 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 8 | B14, B8, B12, B6, B4, B1, B7 | 67.46 |
| `3.3V` | supply | 2 | B7 | 1.80 |
| `GND` | return | 17 | B14, B7, B8, B11, B12, B13, B9, B10, B6, B5, B4 | 113.27 |
| `VUSB` | supply | 8 | B8, B13, B9, B10 | 26.12 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
