# Adafruit Datalogger Shield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **7 of 29 eligible references (24.1%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 29 footprints. The last render placed 7 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| I2C0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP14 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP7, JP9 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | CR1220 | CR1220-THM | No supported OOMP component family could be inferred. |
| C1 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C3 | 0.1uF | C025-025X050 | Component family was inferred, but package size was not. |
| C4 | 100uF/6V | E2,5-5 | Component family was inferred, but package size was not. |
| IC1 | MCP1700-330 | TO92 | No supported OOMP component family could be inferred. |
| IC2 | DS1307 | DIL08 | No supported OOMP component family could be inferred. |
| IC3 | 74125N-LARDO | DIL14-LARDO | No supported OOMP component family could be inferred. |
| ICSP0 | ICSP | 2X03 | No supported OOMP component family could be inferred. |
| JP11 | led pins | 1X02 | Component family was inferred, but package size was not. |
| JP12 | 3v jumper | JP1 | No supported OOMP component family could be inferred. |
| L1 | red | LED3MM | Component family was inferred, but package size was not. |
| L2 | green | LED3MM | Component family was inferred, but package size was not. |
| Q1 | 32.768Khz | TC38H | Component family was inferred, but package size was not. |
| R1 | 2.2K | 0207_10 | Component family was inferred, but package size was not. |
| R2 | 2.2K | 0207_10 | Component family was inferred, but package size was not. |
| R3 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R4 | 1k | 0207_10 | Component family was inferred, but package size was not. |
| R5 | 10K | 0207_10 | Component family was inferred, but package size was not. |
| RESET0 | Reset | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| U$1 | ARDUINODUEMILANOVE-NOHOLES | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| U$2 | SDMMC06132 | 06132 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **404 DRC violations** (224 errors and 180 warnings) and **10 unconnected items**. 22 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Data-Logger-shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [rtc](../../navigation/board_pattern/data_logger/rtc/README.md) / [adafruit](../../navigation/board_pattern/data_logger/rtc/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Datalogger Shield modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Clock and backup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [adafruit](../../navigation/functional_block/clock/realtime/ds1307/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/clock/realtime/ds1307/adafruit/adaf_92bf95/README.md) | IC2 DS1307 (unmatched) · Q1 32.768Khz (unmatched) · BAT0 CR1220 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/indicator/activity/adafruit/adaf_92bf95/README.md) | L2 green (unmatched) · R4 1k (unmatched) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_92bf95_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_92bf95_b3/README.md) | L1 red (unmatched) · R3 1k (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_92bf95/README.md) | R1 2.2K (unmatched) · R2 2.2K (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MCP1700-330](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1700](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/adafruit/adaf_92bf95/README.md) | IC1 MCP1700-330 (unmatched) · C3 0.1uF (unmatched) · C1 100uF/6V (unmatched) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_92bf95/README.md) | C2 0.1uF (unmatched) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_92bf95_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_92bf95_b20/README.md) | C4 100uF/6V (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_92bf95/README.md) | R5 10K (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/configuration/strap/adafruit/adaf_92bf95/README.md) | JP12 3v jumper (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/connector/arduino/adafruit/adaf_92bf95/README.md) | U$1 ARDUINODUEMILANOVE-NOHOLES (unmatched) |
| [B9 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95/README.md) | [JP4 D0-D7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B10 · Card and clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b10](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b10/README.md) | [JP14 PINHD-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b11](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b11/README.md) | [JP7 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B12 · RTC bus row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b12](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b12/README.md) | [JP9 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · Card SPI row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b13](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b13/README.md) | [JP2 d8-aref](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B14 · Indicator taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b14](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b14/README.md) | JP11 led pins (unmatched) |
| [B15 · I²C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b15](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b15/README.md) | [I2C0 rtc pins](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_92bf95_b16](../../navigation/functional_block/connector/header/adafruit/adaf_92bf95_b16/README.md) | [JP1 sd pins](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/logic/buffer/adafruit/adaf_92bf95/README.md) | IC3 74125N-LARDO (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/memory/removable/adafruit/adaf_92bf95/README.md) | U$2 SDMMC06132 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [adafruit](../../navigation/functional_block/programming/debug_port/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/programming/debug_port/adafruit/adaf_92bf95/README.md) | ICSP0 ICSP (unmatched) |
| [B22 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_92bf95](../../navigation/functional_block/programming/reset/adafruit/adaf_92bf95/README.md) | RESET0 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Binary source. Export joins D7 and D8 at JP4.8 and JP2.8. Converted PCB separates them. Keep the discrepancy open.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 145 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

split or absent net Net-(JP2-Pad8) at JP4.8 | split or absent net Net-(JP2-Pad8) at U$1.D7 | terminal difference Net-(JP2-Pad8) [('JP4', '8'), ('U$1', 'D7')] | unmapped nets ['N$101'] | Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle originals unavailable as XML. Export merges D7 and D8 while converted copper separates them.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B8) | Arduino logger buses | RTC_SCL and RTC_SDA serve the clock. MISO, MOSI, SCK and SD_CS serve the card. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | JP4.8 reaches D7 on N$101. JP2.8 reaches D8 on N$111. Only the schematic export joins them. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B10) | Card and clock | SD_CD and SD_WP reach the socket. SQW comes from the RTC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B11) | Power and control | Host power and reset row. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B12) | RTC bus row | RTC_SCL and RTC_SDA share the Arduino A pin row. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Card SPI row | SCK, MOSI and SD_CS reach the buffer. MISO returns from the card. Check D8 on pin 8. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B14) | Indicator taps | Both contacts reach separate LED resistors. |
| [I2C0](oomp_normalized/presentation/functional_blocks.html#B15) | I²C access | RTC_SCL and RTC_SDA reach the DS1307. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | SPI and control | SCK, MOSI, MISO and SD_CS share the card bus. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B21) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->
