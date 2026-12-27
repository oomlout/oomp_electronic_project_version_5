# Hardware/SparkFun_Music_Instrument_Shield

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

OOMP matched **31 of 38 eligible references (81.6%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C13, C14, C15, C16 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C8 | 2 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_470_pico_farad`](https://oom.lt/electronic_capacitor_0402_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10, C11 | 2 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C12 | 1 | [`electronic_capacitor_0402_47_nano_farad`](https://oom.lt/electronic_capacitor_0402_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R10, R11, R12 | 7 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_20_ohm`](https://oom.lt/electronic_resistor_0402_20_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | 12.288MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U3 | VS1053 | LQFP-48 | No supported OOMP component family could be inferred. |
| U4 | 1.8V | SC70 | No supported OOMP component family could be inferred. |
| U5 | AUDIO-JACKSMD2 | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Music_Instrument_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio_shield](../../navigation/board_pattern/audio_shield/README.md) / [midi](../../navigation/board_pattern/audio_shield/midi/README.md) / [sparkfun](../../navigation/board_pattern/audio_shield/midi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Music Instrument Shield modules">](oomp_normalized/presentation/module_square.svg)

[Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Codec clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/clock/crystal/sparkfun/spar_1b296c/README.md) | Q1 12.288MHz (unmatched) · [C3 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C8 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [R1 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/indicator/status/power/sparkfun/spar_1b296c/README.md) | [LED1 Power](https://oom.lt/electronic_led_0603) · [R8 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 1.8V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_1b296c/README.md) | U4 1.8V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B4 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_1b296c_b4](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_1b296c_b4/README.md) | U1 3.3V (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c38e76_b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c38e76_b7/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c38e76_b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c38e76_b7/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c38e76_b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c38e76_b7/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b296c/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b296c/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b296c_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b296c_b6/README.md) | [C10 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b296c_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b296c_b7/README.md) | [C11 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b296c_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b296c_b8/README.md) | [C4 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_1b296c_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_1b296c_b9/README.md) | [C12 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c/README.md) | [R10 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c_b11/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c_b12](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c_b12/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c_b13/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c_b14/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1b296c_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1b296c_b15/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b296c/README.md) | [R9 10](https://oom.lt/electronic_resistor_0402_10_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b296c_b17](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b296c_b17/README.md) | [R13 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b296c_b18](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b296c_b18/README.md) | [R6 20](https://oom.lt/electronic_resistor_0402_20_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_1b296c_b19](../../navigation/functional_block/analog/resistor/sparkfun/spar_1b296c_b19/README.md) | [R7 20](https://oom.lt/electronic_resistor_0402_20_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Vs1053](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [vs1053](../../navigation/functional_block/audio/codec/vs1053/README.md) / [sparkfun](../../navigation/functional_block/audio/codec/vs1053/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/audio/codec/vs1053/sparkfun/spar_1b296c/README.md) | U3 VS1053 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/configuration/strap/sparkfun/spar_1b296c/README.md) | SJ1 NC (unmatched) |
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_1b296c_b22](../../navigation/functional_block/configuration/strap/sparkfun/spar_1b296c_b22/README.md) | SJ2 NC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/connector/arduino/sparkfun/spar_1b296c/README.md) | U2 ARDUINO_SHIELD (unmatched) |
| [B24 · Audio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [sparkfun](../../navigation/functional_block/connector/audio/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/connector/audio/sparkfun/spar_1b296c/README.md) | U5 AUDIO-JACKSMD2 (unmatched) |
| [B25 · Stereo output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/connector/header/sparkfun/spar_1b296c/README.md) | [JP3 External Speaker](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/programming/reset/sparkfun/spar_87cf11/README.md) | S2 Reset (unmatched) |
| [B31 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_1b296c/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B32 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_1b296c_b32](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_1b296c_b32/README.md) | [R14 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_426b34](../../navigation/functional_block/test/contact/sparkfun/spar_426b34/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B34 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_1b296c](../../navigation/functional_block/test/contact/sparkfun/spar_1b296c/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Verify VS1053 vs VS1033. GBUF is separate from ground. SJ2 and R13 can route D3 to RX.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 162 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B23) | Arduino MIDI interface | Serial routing includes SJ1 alongside ARST, VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B25) | Stereo output | LEFT and RIGHT accompany GBUF from U3. |
<!-- catalogue-blocks:end -->
