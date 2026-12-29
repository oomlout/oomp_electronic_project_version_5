# Adafruit DS3231 PiRTC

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

OOMP matched **4 of 6 eligible references (66.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 12 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC2 | 1 | [`electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r`](https://oom.lt/electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4 | 1 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1220 | CR1220 | No supported OOMP component family could be inferred. |
| RPI1 | RASPBERRYPI_2X3 | RASPBERRYPI_2X3_THMSMT | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiRTC-DS3231-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc2ba5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_rtc_ds3231_pcb_adafruit_ds3231_pi_rtc_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [realtime](../../navigation/board_pattern/clock/realtime/README.md) / [example_0015](../board_pattern_clock_realtime/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit DS3231 Pi RTC modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1012/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0909/README.md) |

[Realtime](#circuit-1) | [Coin cell](#circuit-2) | [Data only header](#circuit-3) | [Raspberry pi](#circuit-4)

<a name="circuit-1"></a>
### Realtime · IC2 · DS3231/SO

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Realtime · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc2ba5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [realtime](../../navigation/functional_block/clock/realtime/README.md) / [ds3231](../../navigation/functional_block/clock/realtime/ds3231/README.md) / [example_0004](../functional_block_clock_realtime_ds3231/example/example_0004/README.md)<br>↳ Local bypass · C1 10uF · 3.3V to GND | [IC2 DS3231/SO](https://oom.lt/electronic_ic_clock_management_real_time_clock_soic_16_wide_maxim_integrated_ds3231sn_t_r) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-2"></a>
### Coin cell · B1 · CR1220

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Coin cell · B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc2ba5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0007](../functional_block_battery_coin_cell/example/example_0007/README.md) | B1 CR1220 (unmatched) |

<a name="circuit-3"></a>
### Data only header · JP1 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc2ba5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1261](../functional_block_connector_header/example/example_1261/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-4"></a>
### Raspberry pi · RPI1 · RASPBERRYPI_2X3

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Raspberry pi · RPI1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc2ba5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [example_0023](../functional_block_connector_host_raspberry_pi/example/example_0023/README.md) | RPI1 RASPBERRYPI_2X3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RPI1 carries SCL and SDA. JP1 exposes 32KHZ and SQW. Original IC2 pads 5 through 12 join GND. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 35 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->
