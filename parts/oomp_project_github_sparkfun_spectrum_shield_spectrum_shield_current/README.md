# Hardware/Spectrum_Shield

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

OOMP matched **15 of 21 eligible references (71.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| AUDIO_IN0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C1, C3 | 2 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_33_pico_farad`](https://oom.lt/electronic_capacitor_0603_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C8 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | 3.5mm Audio Jack | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| JP6 | 3.5mm Audio Jack | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| U2 | MSGEQ7SOIC | SOIC8 | No supported OOMP component family could be inferred. |
| U3 | MSGEQ7SOIC | SOIC8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Spectrum_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spectrum_shield_spectrum_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio_shield](../../navigation/board_pattern/audio_shield/README.md) / [analyzer](../../navigation/board_pattern/audio_shield/analyzer/README.md) / [sparkfun](../../navigation/board_pattern/audio_shield/analyzer/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spectrum Shield modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Spectrum channel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [spectrum_analyzer](../../navigation/functional_block/audio/spectrum_analyzer/README.md) / [msgeq7](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/README.md) / [sparkfun](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/sparkfun/spar_ce1ace/README.md) | U2 MSGEQ7SOIC (unmatched) · [C1 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C2 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R2 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) |
| [B2 · Spectrum channel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [spectrum_analyzer](../../navigation/functional_block/audio/spectrum_analyzer/README.md) / [msgeq7](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/README.md) / [sparkfun](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/sparkfun/README.md) / [spar_ce1ace_b2](../../navigation/functional_block/audio/spectrum_analyzer/msgeq7/sparkfun/spar_ce1ace_b2/README.md) | U3 MSGEQ7SOIC (unmatched) · [C3 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C4 33pF](https://oom.lt/electronic_capacitor_0603_33_pico_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R1 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/indicator/status/power/sparkfun/spar_ce1ace/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/configuration/strap/sparkfun/spar_ce1ace/README.md) | [AUDIO_IN0 JUMPER-3PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/connector/arduino/sparkfun/spar_ce1ace/README.md) | U1 ARDUINO_R3_SHIELD (unmatched) |
| [B6 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/connector/contact/sparkfun/spar_ce1ace/README.md) | JP1 3.5mm Audio Jack (unmatched) |
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/connector/contact/sparkfun/spar_ce1ace/README.md) | JP6 3.5mm Audio Jack (unmatched) |
| [B8 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/connector/header/sparkfun/spar_ce1ace/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B9 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ce1ace_b9](../../navigation/functional_block/connector/header/sparkfun/spar_ce1ace_b9/README.md) | [JP3 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_ce1ace](../../navigation/functional_block/input/switch/sparkfun/spar_ce1ace/README.md) | S1 TAC_SWITCHSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce1ace&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_1b639e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_1b639e/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 and U3 share RESET and STROBE. DCOUT returns on ANALOG0 and ANALOG1 for the left and right channels.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AUDIO_IN0](oomp_normalized/presentation/functional_blocks.html#B4) | Stereo input | LEFT and RIGHT reach C1 and C3 with a common ground. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B5) | Arduino analyzer channels | ANALOG0 and ANALOG1 return measurements alongside RESET and STROBE. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Digital I/O | JP2 exposes D6 and D7 on U1. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B9) | Digital I/O | JP3 exposes D8–13 on U1. |
<!-- catalogue-blocks:end -->
