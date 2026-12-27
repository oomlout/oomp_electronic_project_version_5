# Adafruit AR1100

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

OOMP matched **14 of 18 eligible references (77.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| CN1, CN2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_470_ohm`](https://oom.lt/electronic_resistor_0805_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$4, U$5, U$6 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | AR1100_SSOP | TSSOP20-5.3MMBODY | No supported OOMP component family could be inferred. |
| U$7 | FPC_4PIN_12969 | FPC_CONN_1MM_DUAL_4P | No supported OOMP component family could be inferred. |
| X1 | USBMINIB | USB-MINIB | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-AR1100-Resistive-Touch-Controller-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ar1100_resistive_touch_controller_pcb_adafruit_ar1100_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [touch_controller](../../navigation/board_pattern/touch_controller/README.md) / [usb](../../navigation/board_pattern/touch_controller/usb/README.md) / [adafruit](../../navigation/board_pattern/touch_controller/usb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit AR1100 modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Input steering](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [adafruit](../../navigation/functional_block/power_supply/diode_or/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/power_supply/diode_or/adafruit/adaf_7f0f0e/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_7f0f0e/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_2bc9cd_b8](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_2bc9cd_b8/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/indicator/activity/adafruit/adaf_7f0f0e/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R1 470](https://oom.lt/electronic_resistor_0805_470_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/analog/capacitor/adafruit/adaf_7f0f0e/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B4 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/analog/resistor/adafruit/adaf_7f0f0e/README.md) | [R2 20K](https://oom.lt/electronic_resistor_0805_20000_ohm) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [adafruit](../../navigation/functional_block/clock/crystal/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/clock/crystal/adafruit/adaf_7f0f0e/README.md) | Y1 12MHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [adafruit](../../navigation/functional_block/connector/flex/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/connector/flex/adafruit/adaf_7f0f0e/README.md) | U$7 FPC_4PIN_12969 (unmatched) |
| [B7 · Touch contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/connector/header/adafruit/adaf_7f0f0e/README.md) | [CN1 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_7f0f0e_b8](../../navigation/functional_block/connector/header/adafruit/adaf_7f0f0e_b8/README.md) | [CN2 1X4-CLEANBIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [adafruit](../../navigation/functional_block/connector/usb/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/connector/usb/adafruit/adaf_7f0f0e/README.md) | X1 USBMINIB (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Ar1100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f0f0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [ar1100](../../navigation/functional_block/input/touch/ar1100/README.md) / [adafruit](../../navigation/functional_block/input/touch/ar1100/adafruit/README.md) / [adaf_7f0f0e](../../navigation/functional_block/input/touch/ar1100/adafruit/adaf_7f0f0e/README.md) | IC1 AR1100_SSOP (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check AR1100_SSOP against TSSOP20-5.3MMBODY. R2 couples WAKE to X−. D2 and D3 feed VDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 60 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN1](oomp_normalized/presentation/functional_blocks.html#B7) | Touch contacts | X+, X−, Y+ and Y− share IC1 and the flex socket. |
| [CN2](oomp_normalized/presentation/functional_blocks.html#B8) | Serial access | RX and TX reach IC1. +5V feeds D3. |
<!-- catalogue-blocks:end -->
