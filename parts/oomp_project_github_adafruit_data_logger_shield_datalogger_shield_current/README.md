# Adafruit Datalogger Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 29 eligible references (27.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 29 footprints. The last render placed 7 component models. Check model coverage for ICSP0, JP12, RESET0, R1, IC3, IC1, R4, JP11, L1, C3, C2, IC2, BAT0, C1, U$1, C4, L2, R2, R3, R5, Q1, U$2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| I2C0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC2 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [data_logger](../../navigation/board_pattern/data_logger/README.md) / [rtc](../../navigation/board_pattern/data_logger/rtc/README.md) / [example_0003](../board_pattern_data_logger_rtc/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Datalogger Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0593/README.md) · [SPI](../interface_digital_spi/example/example_0258/README.md) · [In-system programming](../interface_programming_isp/example/example_0022/README.md) |
| [Connector standard](../connector_standard/README.md) | [AVR ISP](../connector_standard_programming_avr_isp/example/example_0022/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0277/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0329/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0352/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0456/README.md) |

**Still to verify** · split or absent net Net-(JP2-Pad8) at JP4.8 &#124; split or absent net Net-(JP2-Pad8) at U$1.D7 &#124; terminal difference Net-(JP2-Pad8) &#91;('JP4', '8'), ('U$1', 'D7')&#93; &#124; unmapped nets &#91;'N$101'&#93; &#124; Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. &#124; Binary Eagle originals unavailable as XML. Export merges D7 and D8 while converted copper separates them.

[Realtime](#circuit-1) | [Activity](#circuit-2) | [Pullups · I²C](#circuit-3) | [Linear regulator](#circuit-4) | [Rail bias](#circuit-5) | [Strap](#circuit-6) | [Arduino shield](#circuit-7) | [GPIO header](#circuit-8) | [Power and data header](#circuit-9) | [I²C header](#circuit-10) | [Indicator taps header](#circuit-11) | [SPI header](#circuit-12) | [Buffer](#circuit-13) | [Removable](#circuit-14) | [+5V rail bypass](#circuit-15) | [+3V3 rail bypass](#circuit-16) | [Debug port](#circuit-17) | [Reset](#circuit-18)

<a name="circuit-1"></a>
### Realtime · IC2 · DS1307

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Realtime · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [example_0004](../functional_block_clock_realtime_ds1307/example/example_0004/README.md) | [IC2 DS1307](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_dip_8_maxim_integrated_ds1307n_plus) · Q1 32.768Khz (unmatched) · BAT0 CR1220 (unmatched) |

<a name="circuit-2"></a>
### Activity · green · red

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · L2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0212](../functional_block_indicator_activity/example/example_0212/README.md) | L2 green (unmatched) · R4 1k (unmatched) |
| [B3 · Activity · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0213](../functional_block_indicator_activity/example/example_0213/README.md) | L1 red (unmatched) · R3 1k (unmatched) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0052](../functional_block_communication_i2c_pullups/example/example_0052/README.md) | R1 2.2K (unmatched) · R2 2.2K (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · IC1 · MCP1700-330

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mcp1700](../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_mcp1700/example/example_0001/README.md)<br>↳ Input bypass · C1 100uF/6V · +5V to GND<br>↳ Output bypass · C3 0.1uF · +3V3 to GND | IC1 MCP1700-330 (unmatched) · C3 0.1uF (unmatched) · C1 100uF/6V (unmatched) |

<a name="circuit-5"></a>
### Rail bias · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0427](../functional_block_analog_rail_bias/example/example_0427/README.md) | R5 10K (unmatched) |

<a name="circuit-6"></a>
### Strap · JP12 · 3v jumper

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0214](../functional_block_configuration_strap/example/example_0214/README.md) | JP12 3v jumper (unmatched) |

<a name="circuit-7"></a>
### Arduino shield · U$1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Arduino shield · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0016](../functional_block_connector_arduino/example/example_0016/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U$1 ARDUINODUEMILANOVE-NOHOLES (unmatched) |

<a name="circuit-8"></a>
### GPIO header · 2 × 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0717](../functional_block_connector_header/example/example_0717/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP4 D0-D7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B13 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0721](../functional_block_connector_header/example/example_0721/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 d8-aref](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-9"></a>
### Power and data header · 4 pads · 2.54 mm · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0718](../functional_block_connector_header/example/example_0718/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP14 PINHD-1X4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B11 · Power and data header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0719](../functional_block_connector_header/example/example_0719/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP7 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-10"></a>
### I²C header · 6 pads · 2.54 mm · 2 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · I²C header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0720](../functional_block_connector_header/example/example_0720/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP9 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B15 · I²C header · I2C0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0723](../functional_block_connector_header/example/example_0723/README.md)<br>I2C0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [I2C0 rtc pins](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### Indicator taps header · JP11 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Indicator taps header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0722](../functional_block_connector_header/example/example_0722/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP11 led pins (unmatched) |

<a name="circuit-12"></a>
### SPI header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0724](../functional_block_connector_header/example/example_0724/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 sd pins](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### Buffer · IC3 · 74125N-LARDO

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Buffer · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [example_0015](../functional_block_logic_buffer/example/example_0015/README.md) | IC3 74125N-LARDO (unmatched) |

<a name="circuit-14"></a>
### Removable · U$2 · SDMMC06132

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Removable · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0033](../functional_block_memory_removable/example/example_0033/README.md) | U$2 SDMMC06132 (unmatched) |

<a name="circuit-15"></a>
### +5V rail bypass · C2 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B19 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0538](../functional_block_power_supply_bypass/example/example_0538/README.md) | C2 0.1uF (unmatched) |

<a name="circuit-16"></a>
### +3V3 rail bypass · C4 · 100uF/6V

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B20 · +3V3 rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0539](../functional_block_power_supply_bypass/example/example_0539/README.md) | C4 100uF/6V (unmatched) |

<a name="circuit-17"></a>
### Debug port · ICSP0 · ICSP

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Debug port · ICSP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0008](../functional_block_programming_debug_port/example/example_0008/README.md)<br>ICSP0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [isp](../../navigation/functional_block/connector/isp/README.md) / [header](../../navigation/functional_block/connector/isp/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/isp/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | ICSP0 ICSP (unmatched) |

<a name="circuit-18"></a>
### Reset · RESET0 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0052](../functional_block_programming_reset/example/example_0052/README.md) | RESET0 Reset (unmatched) |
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
