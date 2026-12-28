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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio_shield](../../navigation/board_pattern/audio_shield/README.md) / [midi](../../navigation/board_pattern/audio_shield/midi/README.md) / [example_0001](../board_pattern_audio_shield_midi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Music Instrument Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0088/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0104/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0070/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0106/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0074/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0095/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0038/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal](#circuit-1) | [Indicator](#circuit-2) | [Linear regulator](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Codec](#circuit-8) | [Strap](#circuit-9) | [Arduino shield](#circuit-10) | [Audio](#circuit-11) | [Stereo output header](#circuit-12) | [3.3V rail bypass](#circuit-13) | [1.8V rail bypass](#circuit-14) | [Reset](#circuit-15) | [Reset bias](#circuit-16) | [Test contacts](#circuit-17)

<a name="circuit-1"></a>
### Crystal · Q1 · 12.288MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0091](../functional_block_clock_crystal/example/example_0091/README.md) | Q1 12.288MHz (unmatched) · [C3 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [C8 22pF](https://oom.lt/electronic_capacitor_0402_22_pico_farad) · [R1 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

<a name="circuit-2"></a>
### Indicator · LED1 · Power

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0177](../functional_block_indicator_status_power/example/example_0177/README.md) | [LED1 Power](https://oom.lt/electronic_led_0603) · [R8 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U4 · 1.8V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0044](../functional_block_power_supply_linear_regulator/example/example_0044/README.md)<br>↳ Input bypass · C6 10uF · 3.3V to GND<br>↳ Output bypass · C1 10uF · 1.8V to GND<br>↳ Output bypass · C2 0.1uF · 1.8V to GND | U4 1.8V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U1 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0045](../functional_block_power_supply_linear_regulator/example/example_0045/README.md)<br>↳ Output bypass · C5 0.1uF · 3.3V to GND | U1 3.3V (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · 2 × 10nF · 1.0uF + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0844](../functional_block_analog_capacitor/example/example_0844/README.md) | [C9 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B6 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0845](../functional_block_analog_capacitor/example/example_0845/README.md) | [C10 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B7 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0846](../functional_block_analog_capacitor/example/example_0846/README.md) | [C11 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B8 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0847](../functional_block_analog_capacitor/example/example_0847/README.md) | [C4 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |
| [B9 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0848](../functional_block_analog_capacitor/example/example_0848/README.md) | [C12 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) |

<a name="circuit-6"></a>
### Rail bias · 6 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0962](../functional_block_analog_rail_bias/example/example_0962/README.md) | [R10 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B11 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0963](../functional_block_analog_rail_bias/example/example_0963/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B12 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0964](../functional_block_analog_rail_bias/example/example_0964/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B13 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0965](../functional_block_analog_rail_bias/example/example_0965/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B14 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0966](../functional_block_analog_rail_bias/example/example_0966/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B15 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0967](../functional_block_analog_rail_bias/example/example_0967/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-7"></a>
### Resistor · 2 × 20 · 10 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0572](../functional_block_analog_resistor/example/example_0572/README.md) | [R9 10](https://oom.lt/electronic_resistor_0402_10_ohm) |
| [B17 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0573](../functional_block_analog_resistor/example/example_0573/README.md) | [R13 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B18 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0574](../functional_block_analog_resistor/example/example_0574/README.md) | [R6 20](https://oom.lt/electronic_resistor_0402_20_ohm) |
| [B19 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0575](../functional_block_analog_resistor/example/example_0575/README.md) | [R7 20](https://oom.lt/electronic_resistor_0402_20_ohm) |

<a name="circuit-8"></a>
### Codec · U3 · VS1053

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Codec · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [vs1053](../../navigation/functional_block/audio/codec/vs1053/README.md) / [example_0003](../functional_block_audio_codec_vs1053/example/example_0003/README.md)<br>↳ Local bypass · C15 0.1uF · 3.3V to GND (inferred, 2.73 mm) | U3 VS1053 (unmatched) |
| [B28 · Local bypass for U3 (inferred) · C15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Strap · 2 × NC

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0527](../functional_block_configuration_strap/example/example_0527/README.md) | SJ1 NC (unmatched) |
| [B22 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0528](../functional_block_configuration_strap/example/example_0528/README.md) | SJ2 NC (unmatched) |

<a name="circuit-10"></a>
### Arduino shield · U2 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Arduino shield · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0033](../functional_block_connector_arduino/example/example_0033/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 ARDUINO_SHIELD (unmatched) |

<a name="circuit-11"></a>
### Audio · U5 · AUDIO-JACKSMD2

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Audio · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0029](../functional_block_connector_audio/example/example_0029/README.md) | U5 AUDIO-JACKSMD2 (unmatched) |

<a name="circuit-12"></a>
### Stereo output header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Stereo output header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1512](../functional_block_connector_header/example/example_1512/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 External Speaker](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-13"></a>
### 3.3V rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B26 · 3.3V rail bypass · C13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C13 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B27 · 3.3V rail bypass · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1305](../functional_block_power_supply_bypass/example/example_1305/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-14"></a>
### 1.8V rail bypass · C16 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B29 · 1.8V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0981](../functional_block_power_supply_bypass/example/example_0981/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-15"></a>
### Reset · S2 · Reset

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0172](../functional_block_programming_reset/example/example_0172/README.md) | S2 Reset (unmatched) |

<a name="circuit-16"></a>
### Reset bias · 100k · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0088](../functional_block_programming_reset_bias/example/example_0088/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B32 · Reset bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0089](../functional_block_programming_reset_bias/example/example_0089/README.md) | [R14 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-17"></a>
### Test contacts · 2 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0689](../functional_block_test_contact/example/example_0689/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B34 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0586](../functional_block_test_contact/example/example_0586/README.md) | TP2 TEST-POINT3X5 (unmatched) |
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
