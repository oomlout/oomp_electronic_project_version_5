# Adafruit PCF8523 RTC HVSON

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

OOMP matched **9 of 12 eligible references (75.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC1 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$4 | 2 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| IC2 | RTC_PCF8523/TK | HVSON8_4X4 | No supported OOMP component family could be inferred. |
| Q1 | 32.768 | XTAL3215 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PCF8523-RTC-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pcf8523_rtc_breakout_pcb_adafruit_pcf8523_rtc_hvson_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [realtime](../../navigation/board_pattern/clock/realtime/README.md) / [example_0012](../board_pattern_clock_realtime/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit PCF8523 RTC HVSON modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0821/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0390/README.md) |

[Pullups · I²C](#circuit-1) | [RC filter](#circuit-2) | [Realtime](#circuit-3) | [Coin cell](#circuit-4) | [Crystal](#circuit-5) | [I²C header](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0011](../functional_block_communication_i2c_pullups/example/example_0011/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |

<a name="circuit-2"></a>
### RC filter · R3 · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · RC filter · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rc_filter](../../navigation/functional_block/power_supply/rc_filter/README.md) / [example_0003](../functional_block_power_supply_rc_filter/example/example_0003/README.md) | [R3 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Realtime · RTC_PCF8523/T · RTC_PCF8523/TK

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Realtime · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [pcf8523](../../navigation/functional_block/clock/realtime/pcf8523/README.md) / [example_0007](../functional_block_clock_realtime_pcf8523/example/example_0007/README.md) | [IC1 RTC_PCF8523/T](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_nxp_pcf8523t_1_118) |
| [B4 · Realtime · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [pcf8523](../../navigation/functional_block/clock/realtime/pcf8523/README.md) / [example_0008](../functional_block_clock_realtime_pcf8523/example/example_0008/README.md) | IC2 RTC_PCF8523/TK (unmatched) |

<a name="circuit-4"></a>
### Coin cell · B1 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Coin cell · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0007](../functional_block_battery_coin_cell/example/example_0007/README.md) | B1 CR1220 (unmatched) |

<a name="circuit-5"></a>
### Crystal · Q1 · 32.768

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0054](../functional_block_clock_crystal/example/example_0054/README.md) | Q1 32.768 (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP2 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0240](../functional_block_connector_header/example/example_0240/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 HEADER-1X576MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-7"></a>
### VCC rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c93838&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0680](../functional_block_power_supply_bypass/example/example_0680/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 and IC2 share Q1, VBAT, SQW and bus pins. Population unknown. R3 feeds VDD separately from the VCC pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
