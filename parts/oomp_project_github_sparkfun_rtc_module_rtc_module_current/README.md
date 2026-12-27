# hardware/RTC-Module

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

OOMP matched **6 of 9 eligible references (66.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6, U$7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY12PTH | BATTCON_12MM_PTH | No supported OOMP component family could be inferred. |
| Q1 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |
| U1 | DS1307 | SO08-TIGHT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RTC-Module)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rtc_module_rtc_module_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [realtime](../../navigation/board_pattern/clock/realtime/README.md) / [i2c](../../navigation/board_pattern/clock/realtime/i2c/README.md) / [sparkfun](../../navigation/board_pattern/clock/realtime/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RTC Module modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Clock](#clock-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_3ed2eb](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_3ed2eb/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ2 SOLDERJUMPER_2WAYPASTE1&amp;2&amp;3 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DS1307](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [sparkfun](../../navigation/functional_block/clock/realtime/ds1307/sparkfun/README.md) / [spar_3ed2eb](../../navigation/functional_block/clock/realtime/ds1307/sparkfun/spar_3ed2eb/README.md) | U1 DS1307 (unmatched) |
| [B4 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_3ed2eb](../../navigation/functional_block/clock/crystal/sparkfun/spar_3ed2eb/README.md) | Q1 32.768kHz (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [sparkfun](../../navigation/functional_block/battery/backup/sparkfun/README.md) / [spar_3ed2eb](../../navigation/functional_block/battery/backup/sparkfun/spar_3ed2eb/README.md) | BAT1 BATTERY12PTH (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_3ed2eb](../../navigation/functional_block/connector/header/sparkfun/spar_3ed2eb/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 joins X1 and X2. SJ2 selects 5V bias for SCL and SDA. BAT1 only supplies VBATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
