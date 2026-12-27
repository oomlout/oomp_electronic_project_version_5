# Adafruit GPS Logger Shield v0.2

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

OOMP matched **16 of 25 eligible references (64.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 32 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP9 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED4 | 1 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED5 | 1 | [`electronic_led_0805_green`](https://oom.lt/electronic_led_0805_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9, R10 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$20 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| CN2 | MICROSD | MICROSD | Component family was inferred, but package size was not. |
| FB1 | Ferrite | 0805@1 | The component value could not be normalized into an OOMP ID. |
| RESET0 | Reset | EVQ-Q2 | PCB pad count or mounting type conflicts with the inferred part. |
| SW1 | DPDT-EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | FGPMMOPA6H | FGPMMOPA6H | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ARDUINOR3-DIMENSION | ARDUINOR3 | No supported OOMP component family could be inferred. |
| U4 | 4050 | SOIC16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-GPS-Logger-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gps_logger_shield_pcb_adafruit_gps_logger_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [gps](../../navigation/board_pattern/data_logger/gps/README.md) / [adafruit](../../navigation/board_pattern/data_logger/gps/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit GPS Logger Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/indicator/status/power/adafruit/adaf_a605ed/README.md) | [LED5 green](https://oom.lt/electronic_led_0805_green) · [R10 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/indicator/activity/adafruit/adaf_a605ed/README.md) | [LED1 red](https://oom.lt/electronic_led_0805_red) · [R1 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_a605ed_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_a605ed_b3/README.md) | [LED4 yellow](https://oom.lt/electronic_led_0805_yellow) · [R9 1k](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_a605ed/README.md) | U2 MIC5225-3.3 (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Ferrite](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [adafruit](../../navigation/functional_block/power_supply/ferrite/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/power_supply/ferrite/adafruit/adaf_a605ed/README.md) | FB1 Ferrite (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/analog/capacitor/adafruit/adaf_a605ed/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_a605ed/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [adafruit](../../navigation/functional_block/battery/coin_cell/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/battery/coin_cell/adafruit/adaf_a605ed/README.md) | B1 CR1220 (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gps](../../navigation/functional_block/communication/gps/README.md) / [adafruit](../../navigation/functional_block/communication/gps/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/communication/gps/adafruit/adaf_a605ed/README.md) | U1 FGPMMOPA6H (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/connector/arduino/adafruit/adaf_a605ed/README.md) | U3 ARDUINOR3-DIMENSION (unmatched) |
| [B10 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/connector/header/adafruit/adaf_a605ed/README.md) | [JP1 D0-D7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B11 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a605ed_b11](../../navigation/functional_block/connector/header/adafruit/adaf_a605ed_b11/README.md) | [JP4 D0-D7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B12 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a605ed_b12](../../navigation/functional_block/connector/header/adafruit/adaf_a605ed_b12/README.md) | [U$9 PINHD-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B13 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a605ed_b13](../../navigation/functional_block/connector/header/adafruit/adaf_a605ed_b13/README.md) | [JP6 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B14 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_a605ed_b14](../../navigation/functional_block/connector/header/adafruit/adaf_a605ed_b14/README.md) | [JP9 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B15 · U fl](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rf](../../navigation/functional_block/connector/rf/README.md) / [u_fl](../../navigation/functional_block/connector/rf/u_fl/README.md) / [adafruit](../../navigation/functional_block/connector/rf/u_fl/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/connector/rf/u_fl/adafruit/adaf_a605ed/README.md) | [U$20 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/input/switch/adafruit/adaf_a605ed/README.md) | SW1 DPDT-EG1390 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/adaf_a605ed/README.md) | U4 4050 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/memory/removable/adafruit/adaf_a605ed/README.md) | CN2 MICROSD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a605ed&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_a605ed](../../navigation/functional_block/programming/reset/adafruit/adaf_a605ed/README.md) | RESET0 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW1 routes GPS serial. The 4050 buffers card signals. B1 provides backup and the FIX LED follows U1. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 158 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U3](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino GPS and storage | SW1 routes GPS serial. MISO, MOSI and SCK serve the card alongside SD_CS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Power and control | Host supply and reset reach the Arduino contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B11) | Digital I/O | Digital row includes the selectable GPS serial contacts on SW1. |
| [U$9](oomp_normalized/presentation/functional_blocks.html#B12) | SPI and control | SCK, MOSI, MISO and SD_CS share the host row. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | Control contacts | SD_CD and SD_CS accompany SW1 taps and 3.3V. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
<!-- catalogue-blocks:end -->
