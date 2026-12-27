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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [rfid](../../navigation/board_pattern/rfid/README.md) / [usb](../../navigation/board_pattern/rfid/usb/README.md) / [sparkfun](../../navigation/board_pattern/rfid/usb/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RFID USB Reader modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switched buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/audio/buzzer/sparkfun/spar_449334/README.md) | SG1 BUZZER-SMD (unmatched) · Q1 600mA/40V (unmatched) · [R2 180](https://oom.lt/electronic_resistor_0603_180_ohm) · BUZZ0 buzz (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/indicator/activity/sparkfun/spar_449334/README.md) | [LED1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/analog/capacitor/sparkfun/spar_449334/README.md) | [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_449334/README.md) | [R10 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_449334_b5](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_449334_b5/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Id12 20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rfid](../../navigation/functional_block/communication/rfid/README.md) / [id12_20](../../navigation/functional_block/communication/rfid/id12_20/README.md) / [sparkfun](../../navigation/functional_block/communication/rfid/id12_20/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/communication/rfid/id12_20/sparkfun/spar_449334/README.md) | U1 ID-12/20SMD (unmatched) |
| [B7 · Ch340](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ch340/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/communication/usb_uart/ch340/sparkfun/spar_449334/README.md) | [U5 CH340C](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/connector/header/sparkfun/spar_449334/README.md) | [J1 CONN_07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/connector/usb/sparkfun/spar_449334/README.md) | [J10 USB_C2-LAYER](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_449334](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_449334/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_449334_b11](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_449334_b11/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=449334&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_449334_b12](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_449334_b12/README.md) | [C5 470nF](https://oom.lt/electronic_capacitor_0603_470_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 DATA drives U5 RXI via TX-O. U5 has no TX return on that path. U1 LED drives Q1 via R2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
