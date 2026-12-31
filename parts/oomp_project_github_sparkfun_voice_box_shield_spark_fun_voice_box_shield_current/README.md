# Hardware/SparkFun_VoiceBox_Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **26 of 33 eligible references (78.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 37 footprints. The last render placed 23 component models. Check model coverage for U1, JP2, C8, U2, R11, S1, IC1, R12, R8, C9, JP6.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C12 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C7 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6, C10, C11 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R3, R4, R6, R7, R9, R10, R14 | 8 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R11, R12 | 2 | [`electronic_resistor_0603_28000_ohm`](https://oom.lt/electronic_resistor_0603_28000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R13 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C9 | 100 uF | EIA7343 | Component family was inferred, but package size was not. |
| IC1 | OPAMP-DUALU | SO08 | No supported OOMP component family could be inferred. |
| JP6 | 3.5mm SMD Audio Jack | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| R8 | 10K Trimpot | TRIMPOT-3MM | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | Reset Switch | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELDLABEL | DUEMILANOVE_SHIELD | No supported OOMP component family could be inferred. |
| U2 | SPEAKJETSMD_WIDE | SO-18W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/VoiceBox_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_voice_box_shield_spark_fun_voice_box_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [speech](../../navigation/board_pattern/audio/speech/README.md) / [example_0001](../board_pattern_audio_speech/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Voice Box Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0259/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0397/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0443/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0181/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0154/README.md) |

[RC filter](#circuit-1) | [Amplifier](#circuit-2) | [Activity](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Speech synthesizer](#circuit-6) | [Strap](#circuit-7) | [Arduino shield](#circuit-8) | [Contact](#circuit-9) | [Audio output header](#circuit-10) | [VCC rail bypass](#circuit-11) | [Reset](#circuit-12)

<a name="circuit-1"></a>
### RC filter · R11 · 28k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RC filter · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0010](../functional_block_analog_rc_filter/example/example_0010/README.md) | [R11 28k](https://oom.lt/electronic_resistor_0603_28000_ohm) · [R12 28k](https://oom.lt/electronic_resistor_0603_28000_ohm) · [C4 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C7 10 nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Amplifier · IC1 · OPAMP-DUALU

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0046](../functional_block_audio_amplifier/example/example_0046/README.md) | IC1 OPAMP-DUALU (unmatched) · [C1 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) · [C3 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) · [C6 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · C9 100 uF (unmatched) · [C10 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C11 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R2 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · R8 10K Trimpot (unmatched) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R10 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Activity · LED1 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0650](../functional_block_indicator_activity/example/example_0650/README.md) | [LED1 Green](https://oom.lt/electronic_led_0603_green) · [R13 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-4"></a>
### Capacitor · 2 × 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1059](../functional_block_analog_capacitor/example/example_1059/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1470](../functional_block_analog_rail_bias/example/example_1470/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1471](../functional_block_analog_rail_bias/example/example_1471/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Speech synthesizer · U2 · SPEAKJETSMD_WIDE

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Speech synthesizer · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speech_synthesizer](../../navigation/functional_block/audio/speech_synthesizer/README.md) / [example_0001](../functional_block_audio_speech_synthesizer/example/example_0001/README.md) | U2 SPEAKJETSMD_WIDE (unmatched) |

<a name="circuit-7"></a>
### Strap · JP2 · JUMPER-32-3

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0772](../functional_block_configuration_strap/example/example_0772/README.md) | JP2 JUMPER-32-3 (unmatched) |

<a name="circuit-8"></a>
### Arduino shield · U1 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0045](../functional_block_connector_arduino/example/example_0045/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO_SHIELDLABEL (unmatched) |

<a name="circuit-9"></a>
### Contact · JP6 · 3.5mm SMD Audio Jack

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Contact · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0278](../functional_block_connector_contact/example/example_0278/README.md) | JP6 3.5mm SMD Audio Jack (unmatched) |

<a name="circuit-10"></a>
### Audio output header · JP3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Audio output header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2168](../functional_block_connector_header/example/example_2168/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 Audio Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### VCC rail bypass · C8 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · VCC rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1123](../functional_block_power_supply_bypass/example/example_1123/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-12"></a>
### Reset · S1 · Reset Switch

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7ba5d9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0163](../functional_block_programming_reset/example/example_0163/README.md) | S1 Reset Switch (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 selects TX or D-TX for U2 RX. V_OUT feeds an RC filter before two amplifier stages. SPK is a status line.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 119 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino speech interface | TX and D-TX accompany RDY and speech controls. The RX label has no peer. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Audio output | AUDIO reaches C9 alongside ground. |
<!-- catalogue-blocks:end -->
