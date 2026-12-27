# hardware/Audio-Sound_Breakout-v10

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

OOMP matched **7 of 12 eligible references (58.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_150_ohm`](https://oom.lt/electronic_resistor_0402_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_15000_ohm`](https://oom.lt/electronic_resistor_0402_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | WTV020SD-20S | SSOP_20 | No supported OOMP component family could be inferred. |
| JP3 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | SOT23 | Component family was inferred, but package size was not. |
| U1 | microSD socket | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U2 | MIC5219-3.3YM5 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Audio-Sound_Breakout-WTV020SD)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_audio_sound_breakout_wtv020_sd_audio_sound_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Audio Sound Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Control](#control-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Audio playback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [playback](../../navigation/functional_block/audio/playback/README.md) / [sparkfun](../../navigation/functional_block/audio/playback/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/audio/playback/sparkfun/spar_f4a3ff/README.md) | IC1 WTV020SD-20S (unmatched) · [R1 150](https://oom.lt/electronic_resistor_0402_150_ohm) · [R2 15k](https://oom.lt/electronic_resistor_0402_15000_ohm) · [C1 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 1nF](https://oom.lt/electronic_capacitor_0402_1_nano_farad) |

### Control blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset network](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [control](../../navigation/functional_block/control/README.md) / [reset](../../navigation/functional_block/control/reset/README.md) / [sparkfun](../../navigation/functional_block/control/reset/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/control/reset/sparkfun/spar_f4a3ff/README.md) | Q1 MMBT2222A (unmatched) · [C2 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MIC5219-3.3YM5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521933](../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/spar_f4a3ff/README.md) | U2 MIC5219-3.3YM5 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Playback controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/connector/header/sparkfun/spar_f4a3ff/README.md) | [JP1 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B5 · Speaker and PWM](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f4a3ff_b5](../../navigation/functional_block/connector/header/sparkfun/spar_f4a3ff_b5/README.md) | [JP2 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B6 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/connector/jst/sparkfun/spar_f4a3ff/README.md) | JP3 M02-JST-2MM-SMT (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4a3ff&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_f4a3ff](../../navigation/functional_block/memory/removable/sparkfun/spar_f4a3ff/README.md) | U1 microSD socket (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

WTV020SD drives the card socket via SDCK/SDCS/SDDI/SDDO. Q1 is marked NPN with base grounded, collector on 3.3V and emitter on RESET. Reset action uncertain.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 66 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | Playback controls | PREV, PLAY, NEXT, BUSY, DIN and DCLK reach IC1. VCC supplies U2. The card bus is separate. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B5) | Speaker and PWM | SPK- and SPK+ reach IC1.8 and .7, PWM reaches PAD_EQO. RESET reaches C2 and Q1. NC is isolated. |
<!-- catalogue-blocks:end -->
