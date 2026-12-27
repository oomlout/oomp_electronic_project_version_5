# pcb/powerDeliveryBoard/CH549_typeC_Power_Delivery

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J3 | 629722000214 | 629722000214 | No supported OOMP component family could be inferred. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | TACTILE_SWITCH_SMD_6.2MM_TALL | No supported OOMP component family could be inferred. |
| U1 | MCP1703CB | SOT23 | No supported OOMP component family could be inferred. |
| U2 | CH549G | MY_IC_SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch549_type_c_power_delivery_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [usb_c](../../navigation/board_pattern/mcu_breakout/usb_c/README.md) / [adafruit](../../navigation/board_pattern/mcu_breakout/usb_c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="CH549 type C Power Delivery modules">](oomp_normalized/presentation/module_square.svg)

[Input](#input-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks)

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · D+ control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/input/switch/adafruit/adaf_bd018a/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL (unmatched) · [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/indicator/activity/adafruit/adaf_bd018a/README.md) | [LED2 P2.2](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/indicator/status/power/adafruit/adaf_bd018a/README.md) | [LED1 PWR](https://oom.lt/electronic_led_0805) · [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · CH549G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch549g](../../navigation/functional_block/controller/microcontroller/ch549g/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/ch549g/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/controller/microcontroller/ch549g/adafruit/adaf_bd018a/README.md) | U2 CH549G (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MCP1703CB](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1703](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/power_supply/linear_regulator/mcp1703/adafruit/adaf_bd018a/README.md) | U1 MCP1703CB (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a/README.md) | [J4 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a/README.md) | [J5 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a_b8](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a_b8/README.md) | [J1 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_bd018a_b9](../../navigation/functional_block/connector/header/adafruit/adaf_bd018a_b9/README.md) | [J2 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B10 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd018a&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_bd018a](../../navigation/functional_block/connector/usb/adafruit/adaf_bd018a/README.md) | J3 629722000214 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J3 CC1 and CC2 reach P1.4 and P1.5. S1 can bias D+ through R1. J4 and J5 expose VUSB ahead of U1. P5.1 and P5.0 reach D+ and D-. LED2 reports P2.2. Firmware and PD negotiation unknown. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 6 | B5, B9, B3, B1, B4 | 54.64 |
| `3.3V` | supply | 2 | B4 | 1.80 |
| `GND` | return | 15 | B5, B4, B8, B9, B10, B6, B7, B3, B2 | 115.30 |
| `VUSB` | supply | 8 | B5, B10, B6, B7 | 37.49 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
