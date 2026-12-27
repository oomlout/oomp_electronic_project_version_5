# pcb/keyboard/ch552_3key_keyboard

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

OOMP matched **6 of 10 eligible references (60.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| USB1 | 1 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| KEY1 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |
| KEY2 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |
| KEY3 | KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED | MXHSPCB-1U-SMDLED | Component family was inferred, but package size was not. |
| U2 | CH552G | MY_IC_SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/ch55xduino)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_ch55xduino_ch552_3key_keyboard_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [keyboard](../../navigation/board_pattern/keyboard/README.md) / [adafruit](../../navigation/board_pattern/keyboard/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ch552 3key keyboard modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_1846ab_b1](../../navigation/functional_block/indicator/activity/adafruit/adaf_1846ab_b1/README.md) | [LED2 P3.3](https://oom.lt/electronic_led_0805) · [R3 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CH552G](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [ch552g](../../navigation/functional_block/controller/microcontroller/ch552g/README.md) / [adafruit](../../navigation/functional_block/controller/microcontroller/ch552g/adafruit/README.md) / [adaf_1846ab_b2](../../navigation/functional_block/controller/microcontroller/ch552g/adafruit/adaf_1846ab_b2/README.md) | U2 CH552G (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_1846ab_b3](../../navigation/functional_block/analog/resistor/adafruit/adaf_1846ab_b3/README.md) | [R1 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_1846ab_b4](../../navigation/functional_block/configuration/strap/adafruit/adaf_1846ab_b4/README.md) | SJ1 SJ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_1846ab_b5](../../navigation/functional_block/connector/usb/adafruit/adaf_1846ab_b5/README.md) | [USB1 ZX62-B-5PA](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [adafruit](../../navigation/functional_block/input/illuminated_switch/adafruit/README.md) / [adaf_1846ab_b6](../../navigation/functional_block/input/illuminated_switch/adafruit/adaf_1846ab_b6/README.md) | KEY1 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |
| [B7 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [adafruit](../../navigation/functional_block/input/illuminated_switch/adafruit/README.md) / [adaf_1846ab_b7_revision_2](../../navigation/functional_block/input/illuminated_switch/adafruit/adaf_1846ab_b7_revision_2/README.md) | KEY2 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |
| [B8 · Illuminated switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [illuminated_switch](../../navigation/functional_block/input/illuminated_switch/README.md) / [adafruit](../../navigation/functional_block/input/illuminated_switch/adafruit/README.md) / [adaf_1846ab_b8_revision_2](../../navigation/functional_block/input/illuminated_switch/adafruit/adaf_1846ab_b8_revision_2/README.md) | KEY3 KEYSWITCH-SMDLED-MXHSPCB-1U-SMDLED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1846ab&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_1846ab_b9](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_1846ab_b9/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
