# 7 seg featherwing rev A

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

OOMP matched **7 of 10 eligible references (70.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5 | 3 | [`electronic_resistor_0805_47000_ohm`](https://oom.lt/electronic_resistor_0805_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| LED2 | DISP_SEGMENT_4DIGIT_BL-Q56C43 | SEGMENT-BL-Q56C43 | Component family was inferred, but package size was not. |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| U2 | HT16K33_SOP28_SKINNY | SOP28_300MIL_SKINNY | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-LED-Backpack-FeatherWing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_led_backpack_feather_wing_pcb_7_seg_featherwing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [i2c](../../navigation/board_pattern/display_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="7 seg featherwing modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Digit driver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [led_driver](../../navigation/functional_block/display/led_driver/README.md) / [ht16k33](../../navigation/functional_block/display/led_driver/ht16k33/README.md) / [adafruit](../../navigation/functional_block/display/led_driver/ht16k33/adafruit/README.md) / [adaf_7ad396](../../navigation/functional_block/display/led_driver/ht16k33/adafruit/adaf_7ad396/README.md) | U2 HT16K33_SOP28_SKINNY (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B4 · Four-digit display](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [seven_segment](../../navigation/functional_block/display/seven_segment/README.md) / [adafruit](../../navigation/functional_block/display/seven_segment/adafruit/README.md) / [adaf_7ad396](../../navigation/functional_block/display/seven_segment/adafruit/adaf_7ad396/README.md) | LED2 DISP_SEGMENT_4DIGIT_BL-Q56C43 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Row straps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_7ad396](../../navigation/functional_block/configuration/address/adafruit/adaf_7ad396/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R4 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) · A0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R3 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) · A1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R5 47K](https://oom.lt/electronic_resistor_0805_47000_ohm) · A2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_3c691f](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_3c691f/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ad396&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_7ad396](../../navigation/functional_block/connector/header/feather/adafruit/adaf_7ad396/README.md) | MS1 FEATHERWING (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ROW2, ROW1 and ROW0 double as A0, A1 and A2. LED2 has two lands on A1. USB and VBAT export-only nets are absent in source. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 90 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B5) | Digit control | SCL and SDA feed U2 with VDD pull-ups. MS1 supplies 3V and GND. |
<!-- catalogue-blocks:end -->
