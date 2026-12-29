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

OOMP matched **7 of 9 eligible references (77.8%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_clock_management_real_time_clock_calendar_soic_8_maxim_integrated_ds1307z_plus_t_and_r`](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_maxim_integrated_ds1307z_plus_t_and_r) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$6, U$7 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY12PTH | BATTCON_12MM_PTH | No supported OOMP component family could be inferred. |
| Q1 | 32.768kHz | CRYSTAL-32KHZ-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RTC-Module)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rtc_module_rtc_module_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [realtime](../../navigation/board_pattern/clock/realtime/README.md) / [example_0007](../board_pattern_clock_realtime/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RTC Module modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0261/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0117/README.md) |

[Pullups · I²C](#circuit-1) | [Realtime](#circuit-2) | [Backup](#circuit-3) | [Crystal](#circuit-4) | [I²C header](#circuit-5) | [5V rail bypass](#circuit-6)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0158](../functional_block_communication_i2c_pullups/example/example_0158/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ2 SOLDERJUMPER_2WAYPASTE1&amp;2&amp;3 (unmatched) |

<a name="circuit-2"></a>
### Realtime · U1 · DS1307

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Realtime · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds1307](../../navigation/functional_block/clock/realtime/ds1307/README.md) / [example_0007](../functional_block_clock_realtime_ds1307/example/example_0007/README.md) | [U1 DS1307](https://oom.lt/electronic_ic_clock_management_real_time_clock_calendar_soic_8_maxim_integrated_ds1307z_plus_t_and_r) |

<a name="circuit-3"></a>
### Backup · BAT1 · BATTERY12PTH

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Backup · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [backup](../../navigation/functional_block/battery/backup/README.md) / [example_0012](../functional_block_battery_backup/example/example_0012/README.md) | BAT1 BATTERY12PTH (unmatched) |

<a name="circuit-4"></a>
### Crystal · Q1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0100](../functional_block_clock_crystal/example/example_0100/README.md) | Q1 32.768kHz (unmatched) |

<a name="circuit-5"></a>
### I²C header · JP1 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1697](../functional_block_connector_header/example/example_1697/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-6"></a>
### 5V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · 5V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ed2eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q1 joins X1 and X2. SJ2 selects 5V bias for SCL and SDA. BAT1 only supplies VBATT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
