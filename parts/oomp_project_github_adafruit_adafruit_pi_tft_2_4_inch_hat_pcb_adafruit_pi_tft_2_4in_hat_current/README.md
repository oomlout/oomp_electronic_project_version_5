# Adafruit PiTFT 2.4in HAT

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

OOMP matched **18 of 29 eligible references (62.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q4 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R9, R12, R13 | 4 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| JP2 | CID:2608 | 2X13_SMT_MALE | Component family was inferred, but package size was not. |
| RPI1 | RASPBERRYPI_BPLUS_HATNOSLOTS | PI_HAT_NOSLOTS | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW5 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| U1 | CAT24C32 | SOIC8_150MIL | No supported OOMP component family could be inferred. |
| U2 | STMPE610 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_240X320_50PIN-2.4IN | TFT_2.4IN_240X320_50PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiTFT-2.4-Inch-HAT-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_2_4_inch_hat_pcb_adafruit_pi_tft_2_4in_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi TFT 2.4in HAT modules">](oomp_normalized/presentation/module_square.svg)

[Memory](#memory-blocks) | [Programming](#programming-blocks) | [Drive](#drive-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · HAT identity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [cat24c32](../../navigation/functional_block/memory/eeprom/cat24c32/README.md) / [adafruit](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/memory/eeprom/cat24c32/adafruit/adaf_09231e/README.md) | U1 CAT24C32 (unmatched) · [R5 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R9 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · [R13 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ1 WP (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/programming/reset/adafruit/adaf_09231e/README.md) | IC5 AXP803 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/drive/backlight/adafruit/adaf_09231e/README.md) | [Q4 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R12 3.9K](https://oom.lt/electronic_resistor_0805_3900_ohm) · SJ2 BACKLITE (unmatched) · [D1 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · TFT and LED feeds](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/display/panel/adafruit/adaf_09231e/README.md) | U$2 DISP_LCD_240X320_50PIN-2.4IN (unmatched) · [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R3 100](https://oom.lt/electronic_resistor_0805_100_ohm) · [R4 100](https://oom.lt/electronic_resistor_0805_100_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_2221fd_b12](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_2221fd_b12/README.md) | R8 DNP (unmatched) |
| [B7 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_2221fd](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_2221fd/README.md) | [R10 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B8 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_2221fd_b14](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_2221fd_b14/README.md) | [R11 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pi buses and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/connector/header/adafruit/adaf_09231e/README.md) | JP2 CID:2608 (unmatched) |
| [B10 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/connector/host/raspberry_pi/adafruit/adaf_09231e/README.md) | RPI1 RASPBERRYPI_BPLUS_HATNOSLOTS (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/input/switch/adafruit/adaf_09231e/README.md) | SW1 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B12 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_09231e_b12](../../navigation/functional_block/input/switch/adafruit/adaf_09231e_b12/README.md) | SW2 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B13 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_09231e_b13](../../navigation/functional_block/input/switch/adafruit/adaf_09231e_b13/README.md) | SW3 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_09231e_b14](../../navigation/functional_block/input/switch/adafruit/adaf_09231e_b14/README.md) | SW4 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_09231e_b15](../../navigation/functional_block/input/switch/adafruit/adaf_09231e_b15/README.md) | SW5 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B16 · Stmpe610](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [stmpe610](../../navigation/functional_block/input/touch/stmpe610/README.md) / [adafruit](../../navigation/functional_block/input/touch/stmpe610/adafruit/README.md) / [adaf_09231e](../../navigation/functional_block/input/touch/stmpe610/adafruit/adaf_09231e/README.md) | U2 STMPE610 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_8702d6](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_8702d6/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_b7ddcd](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_b7ddcd/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09231e&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The TFT and STMPE610 share SPI with separate selects. Check the APX/AXP supervisor marking. SJ2 links GPIO18 via D1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 196 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Pi buses and GPIO | SPI clock and data, SCL/SDA, RXD/TXD and GPIO share the Pi host nets. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B10) | Pi display and touch | SPI clock and data accompany TFT_CS_3V, RT_CS_3V, TFT_DC_3V and RT_INT. |
<!-- catalogue-blocks:end -->
