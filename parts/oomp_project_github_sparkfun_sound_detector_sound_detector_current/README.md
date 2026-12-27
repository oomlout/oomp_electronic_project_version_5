# hardware/sound-detector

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

OOMP matched **26 of 31 eligible references (83.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R16 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R10, R13 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R11, R14 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R9 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R15, R18, R19 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| D2 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| IC1 | LMV324 | SO014 | No supported OOMP component family could be inferred. |
| MIC1 | MIC9.7MM | MIC-9.7MM | No supported OOMP component family could be inferred. |
| R17 | GAIN | AXIAL-0.1EZ | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Sound_Detector)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sound_detector_sound_detector_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="sound detector modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Analog](#analog-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Microphone input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [sparkfun](../../navigation/functional_block/audio/microphone/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/audio/microphone/sparkfun/spar_39cfa9/README.md) | MIC1 MIC9.7MM (unmatched) · [R1 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Sound detection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [sparkfun](../../navigation/functional_block/audio/amplifier/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/audio/amplifier/sparkfun/spar_39cfa9/README.md) | IC1 LMV324 (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · R17 GAIN (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R19 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B3 · Envelope detector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [sparkfun](../../navigation/functional_block/audio/filter/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/audio/filter/sparkfun/spar_39cfa9/README.md) | [D1 RB751](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) · [D2 RB751](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) · [R7 22K](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Gate reference](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_39cfa9/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R12 3.3k](https://oom.lt/electronic_resistor_0603_3300_ohm) |
| [B5 · Gate feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/analog/resistor/sparkfun/spar_39cfa9/README.md) | [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R14 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R15 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_39cfa9_b7](../../navigation/functional_block/analog/resistor/sparkfun/spar_39cfa9_b7/README.md) | [R18 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_39cfa9_b8](../../navigation/functional_block/analog/resistor/sparkfun/spar_39cfa9_b8/README.md) | [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/indicator/activity/sparkfun/spar_39cfa9/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R16 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · SJ1 Disable LED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Audio, envelope and gate](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/connector/header/sparkfun/spar_39cfa9/README.md) | [JP1 IO Connector](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39cfa9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_39cfa9](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_39cfa9/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R17 GAIN is parallel with R3. SJ1 can connect D3 to the gate stage before R15. Fit unknown. LMV324 A amplifies, C rectifies, D buffers AMPENV, B compares with feedback.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Audio, envelope and gate | Pins 5, 4 and 3 receive AUDIO, ENVELOPE and GATE via R19, R18 and R15. SJ1 controls the LED branch. |
<!-- catalogue-blocks:end -->
