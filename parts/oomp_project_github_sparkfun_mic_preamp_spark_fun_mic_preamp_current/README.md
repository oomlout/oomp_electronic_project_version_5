# Hardware/SparkFun_Mic-Preamp-v12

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

OOMP matched **8 of 21 eligible references (38.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3, U$4, U$5 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C2 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C3 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| C4 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C5 | 10uF | CPOL-RADIAL-10UF-25V | Component family was inferred, but package size was not. |
| J1 | POWER_JACKRCA_LOCK | RCA_LOCK | No supported OOMP component family could be inferred. |
| LED1 | Red | LED5MM | Component family was inferred, but package size was not. |
| Q1 | TRANSISTOR_NPN_2PTH | TO-92 | Component family was inferred, but package size was not. |
| R1 | 120 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 2.2K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 4.7K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 220K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | On/Off | SWITCH-SPDT_LOCK.007S | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mic_Preamp)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mic_preamp_spark_fun_mic_preamp_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [microphone](../../navigation/board_pattern/audio/microphone/README.md) / [example_0003](../board_pattern_audio_microphone/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Mic Preamp modules">](oomp_normalized/presentation/module_square.svg)

[Filter](#circuit-1) | [Amplifier](#circuit-2) | [Input](#circuit-3) | [Audio](#circuit-4) | [Dynamic mic input header](#circuit-5) | [Power header](#circuit-6)

<a name="circuit-1"></a>
### Filter · S1 · On/Off

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Filter · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [filter](../../navigation/functional_block/power_supply/filter/README.md) / [example_0009](../functional_block_power_supply_filter/example/example_0009/README.md) | S1 On/Off (unmatched) · LED1 Red (unmatched) · R1 120 (unmatched) · C4 100uF (unmatched) |

<a name="circuit-2"></a>
### Amplifier · Q1 · TRANSISTOR_NPN_2PTH

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0045](../functional_block_audio_amplifier/example/example_0045/README.md) | Q1 TRANSISTOR_NPN_2PTH (unmatched) · R2 2.2K (unmatched) · R4 220K (unmatched) · C3 10uF (unmatched) |

<a name="circuit-3"></a>
### Input · C1 · 10uF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Input · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0008](../functional_block_audio_input/example/example_0008/README.md) | C1 10uF (unmatched) · C2 10uF (unmatched) · C5 10uF (unmatched) · R3 4.7K (unmatched) |

<a name="circuit-4"></a>
### Audio · J1 · POWER_JACKRCA_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Audio · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0039](../functional_block_connector_audio/example/example_0039/README.md) | J1 POWER_JACKRCA_LOCK (unmatched) |

<a name="circuit-5"></a>
### Dynamic mic input header · 3 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Dynamic mic input header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1989](../functional_block_connector_header/example/example_1989/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · Electret mic input header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1990](../functional_block_connector_header/example/example_1990/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Preamp output header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1991](../functional_block_connector_header/example/example_1991/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-6"></a>
### Power header · JP3 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6552fa&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2470](../functional_block_connector_header/example/example_2470/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 is wired for audio despite the POWER_JACK name. S1, LED1 and R1 are in series between VCC and the filtered rail. Switch state unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 37 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Dynamic mic input | DYNAMIC_+ couples to Q1 base via C5. Pin 1 is GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Electret mic input | ELECTRET_+ takes bias from R3 and couples through C2 and C1 to Q1 base. Pin 1 is GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Switched preamp power | VCC reaches S1 before LED1 and R1. GND reaches Q1 emitter. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B8) | Preamp output | OUTPUT_+ couples via C3 from Q1 collector. The same net reaches J1 PWR. |
<!-- catalogue-blocks:end -->
