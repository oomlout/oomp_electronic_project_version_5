# Hardware/A111_Pulsed_Radar_Breakout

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

OOMP matched **14 of 19 eligible references (73.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C7 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C6, C8, C9, C10 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J4 | RASPBERRYPI-26-PIN-GPIO | 2X13 | No supported OOMP component family could be inferred. |
| U1 | A111 | A111 | No supported OOMP component family could be inferred. |
| U2 | AP2127K-1.8V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | TXB0108DQSR | UFDFN-20 | No supported OOMP component family could be inferred. |
| Y1 | 26MHz | CRYSTAL-SMD-3.2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Pulsed_Radar_Breakout_A111)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [spi](../../navigation/board_pattern/sensor_breakout/spi/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="A111 Pulsed Radar Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Radar clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal_network/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/clock/crystal_network/sparkfun/spar_259aa0/README.md) | [Y1 26MHz](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_26_mhz_20_pf) (candidate) · [C3 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) · [C4 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · AP2127K-1.8V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2127/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/power_supply/linear_regulator/ap2127/sparkfun/spar_259aa0/README.md) | U2 AP2127K-1.8V (unmatched) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · A111](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [radar](../../navigation/functional_block/sensor/radar/README.md) / [a111](../../navigation/functional_block/sensor/radar/a111/README.md) / [sparkfun](../../navigation/functional_block/sensor/radar/a111/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/sensor/radar/a111/sparkfun/spar_259aa0/README.md) | U1 A111 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_259aa0/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Supply select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [sparkfun](../../navigation/functional_block/configuration/supply_select/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/configuration/supply_select/sparkfun/spar_259aa0/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [breakout](../../navigation/functional_block/connector/header/breakout/README.md) / [sparkfun](../../navigation/functional_block/connector/header/breakout/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/connector/header/breakout/sparkfun/spar_259aa0/README.md) | [J1 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B7 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [sparkfun](../../navigation/functional_block/connector/header/raspberry_pi/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/connector/header/raspberry_pi/sparkfun/spar_259aa0/README.md) | J4 RASPBERRYPI-26-PIN-GPIO (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_259aa0](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_259aa0/README.md) | U4 TXB0108DQSR (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J4 parallel the radar interface. BYP0 can join VIN and VCCIO. U4 translates six signals to the 1.8V domain.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 136 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | Radar host | MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B7) | Radar host | MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO. |
<!-- catalogue-blocks:end -->
