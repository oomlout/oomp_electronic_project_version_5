# hardware/sparkpunk

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sparkpunk_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 70 eligible references (34.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 75 footprints. The last render placed 0 component models. Check model coverage for C1, S2, S6, JP14, JP5, C10, S3, JP7, S4, C4, C6, S5, JP12, D2, JP10, JP8, C13, JP17, C15, C2, C3, IC3, S1, JP16, C14, C11, JP11, JP9, IC2, D3, JP2, C16, C8, JP1, JP15, C7, C12, JP13, IC1, RV3, IC4, JP3, C5, D1, C9, J1, JP6, JP4, BAT1. The match total includes 7 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17 | 17 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| RV1, RV2, RV4 | 3 | [`mechanical_mounting_hole_1_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | 9V | BC9VPC_KIT | No supported OOMP component family could be inferred. |
| C1 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C3 | 1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C4 | .47uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C5 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C6 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C7 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C8 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C9 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C10 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C11 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C12 | 1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C13 | 1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C14 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C15 | 10uf/25V | CPOL-RADIAL-10UF-25V-KIT | Component family was inferred, but package size was not. |
| C16 | .1uf | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| D1 | 1n4148 | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| D2 | 1n4148 | DIODE-1N4148-KIT | Component family was inferred, but package size was not. |
| D3 | 1n5819 | DIODE-1N4001-KIT | Component family was inferred, but package size was not. |
| IC1 | 7556 | DIL14-KIT | No supported OOMP component family could be inferred. |
| IC2 | CD4013B | DIL14-KIT | No supported OOMP component family could be inferred. |
| IC3 | LM358 | DIP08-KIT | No supported OOMP component family could be inferred. |
| IC4 | LM358 | DIP08-KIT | No supported OOMP component family could be inferred. |
| J1 | AUDIO-JACK2KIT | AUDIO-JACK-KIT | No supported OOMP component family could be inferred. |
| R1 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R2 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R3 | 470 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R4 | 470 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R5 | 1Meg | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R6 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R7 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R8 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R9 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R10 | 100k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R11 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R12 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R13 | 10k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R14 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| RV3 | 10k | POT_PANASONIC_DUAL_VERT_KIT | PCB pad count or mounting type conflicts with the inferred part. |
| S1 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S3 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S4 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S5 | SWITCH-MOMENTARY-LEDEZ | TACTILE-PTH-LED-12MM-EZ | Component family was inferred, but package size was not. |
| S6 | SPDT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Sparkpunk)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sparkpunk_sparkpunk_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0004](../board_pattern_audio/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="sparkpunk modules">](oomp_normalized/presentation/module_square.svg)

[Timer](#circuit-1) | [Enable](#circuit-2) | [Diode](#circuit-3) | [Filter](#circuit-4) | [Input](#circuit-5) | [Output](#circuit-6) | [Audio](#circuit-7) | [Data only header](#circuit-8) | [Return only header](#circuit-9) | [Mixer input header](#circuit-10) | [Power header](#circuit-11) | [Flip flop](#circuit-12) | [VCC rail bypass](#circuit-13)

<a name="circuit-1"></a>
### Timer · IC1 · 7556

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Timer · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [timer](../../navigation/functional_block/clock/timer/README.md) / [7556](../../navigation/functional_block/clock/timer/7556/README.md) / [example_0001](../functional_block_clock_timer_7556/example/example_0001/README.md) | IC1 7556 (unmatched) · C1 .1uf (unmatched) · C2 .1uf (unmatched) · C3 1uf (unmatched) · C4 .47uf (unmatched) · R1 10k (unmatched) · R2 10k (unmatched) · [RV1 10k](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) · [RV2 10k](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) · R3 470 (unmatched) · R4 470 (unmatched) |

<a name="circuit-2"></a>
### Enable · S5 · SWITCH-MOMENTARY-LEDEZ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Enable · S5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable](../../navigation/functional_block/configuration/enable/README.md) / [example_0004](../functional_block_configuration_enable/example/example_0004/README.md) | S5 SWITCH-MOMENTARY-LEDEZ (unmatched) · R14 1k (unmatched) · D1 1n4148 (unmatched) · D2 1n4148 (unmatched) · R5 1Meg (unmatched) |

<a name="circuit-3"></a>
### Diode · BAT1 · 9V

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Diode · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode](../../navigation/functional_block/power_supply/diode/README.md) / [example_0002](../functional_block_power_supply_diode/example/example_0002/README.md) | BAT1 9V (unmatched) · S6 SPDT (unmatched) · D3 1n5819 (unmatched) |

<a name="circuit-4"></a>
### Filter · IC3 · LM358

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Filter · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [filter](../../navigation/functional_block/audio/filter/README.md) / [example_0009](../functional_block_audio_filter/example/example_0009/README.md) | IC3 LM358 (unmatched) · R11 10k (unmatched) · R12 10k (unmatched) · R13 10k (unmatched) · RV3 10k (unmatched) · C11 .1uf (unmatched) · C12 1uf (unmatched) · C13 1uf (unmatched) |

<a name="circuit-5"></a>
### Input · 4 × SPDT · 10uf/25V

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Input · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0001](../functional_block_audio_input/example/example_0001/README.md) | C6 10uf/25V (unmatched) · R6 100k (unmatched) |
| [B6 · Input · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0002](../functional_block_audio_input/example/example_0002/README.md) | S1 SPDT (unmatched) · C7 10uf/25V (unmatched) · R7 100k (unmatched) |
| [B7 · Input · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0003](../functional_block_audio_input/example/example_0003/README.md) | S2 SPDT (unmatched) · C8 10uf/25V (unmatched) · R8 100k (unmatched) |
| [B8 · Input · S3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0004](../functional_block_audio_input/example/example_0004/README.md) | S3 SPDT (unmatched) · C9 10uf/25V (unmatched) · R9 100k (unmatched) |
| [B9 · Input · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0005](../functional_block_audio_input/example/example_0005/README.md) | S4 SPDT (unmatched) · C10 10uf/25V (unmatched) · R10 100k (unmatched) |

<a name="circuit-6"></a>
### Output · IC4 · LM358

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Output · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output](../../navigation/functional_block/audio/output/README.md) / [example_0003](../functional_block_audio_output/example/example_0003/README.md) | IC4 LM358 (unmatched) · [RV4 10k](https://oom.lt/mechanical_mounting_hole_1_mm_round_plated) · C14 10uf/25V (unmatched) · C15 10uf/25V (unmatched) |

<a name="circuit-7"></a>
### Audio · J1 · AUDIO-JACK2KIT

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Audio · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0028](../functional_block_connector_audio/example/example_0028/README.md) | J1 AUDIO-JACK2KIT (unmatched) |

<a name="circuit-8"></a>
### Data only header · 8 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1420](../functional_block_connector_header/example/example_1420/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP7 CAP1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1421](../functional_block_connector_header/example/example_1421/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP1 CV1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1422](../functional_block_connector_header/example/example_1422/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP2 CV2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1423](../functional_block_connector_header/example/example_1423/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP8 GATE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B20 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1427](../functional_block_connector_header/example/example_1427/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP4 P1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B22 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1429](../functional_block_connector_header/example/example_1429/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP6 P2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B24 · Data only header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1431](../functional_block_connector_header/example/example_1431/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP11 P3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B25 · Data only header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1432](../functional_block_connector_header/example/example_1432/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [JP12 P4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-9"></a>
### Return only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Return only header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1424](../functional_block_connector_header/example/example_1424/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP15 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B17 · Return only header · JP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1424](../functional_block_connector_header/example/example_1424/README.md)<br>JP17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP17 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### Mixer input header · 6 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Mixer input header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1425](../functional_block_connector_header/example/example_1425/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP9 IN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B19 · Timer 1 output header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1426](../functional_block_connector_header/example/example_1426/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP3 P1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B21 · Timer 2 output header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1428](../functional_block_connector_header/example/example_1428/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP5 P2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B23 · Filter feedback header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1430](../functional_block_connector_header/example/example_1430/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP10 P3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B26 · Filter output header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1433](../functional_block_connector_header/example/example_1433/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP13 P4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B27 · Jack switch header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1434](../functional_block_connector_header/example/example_1434/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP14 SPK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-11"></a>
### Power header · JP16 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Power header · JP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1435](../functional_block_connector_header/example/example_1435/README.md)<br>JP16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP16 VCC](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-12"></a>
### Flip flop · IC2 · CD4013B

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Flip flop · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [flip_flop](../../navigation/functional_block/logic/flip_flop/README.md) / [cd4013](../../navigation/functional_block/logic/flip_flop/cd4013/README.md) / [example_0001](../functional_block_logic_flip_flop_cd4013/example/example_0001/README.md) | IC2 CD4013B (unmatched) |

<a name="circuit-13"></a>
### VCC rail bypass · 2 × .1uf

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · VCC rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0962](../functional_block_power_supply_bypass/example/example_0962/README.md) | C16 .1uf (unmatched) |
| [B31 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=135f0c&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0962](../functional_block_power_supply_bypass/example/example_0962/README.md) | C5 .1uf (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1/2 tap CV/CV2 despite VCC2/VCC1 names. IC2 clocks use PITCH1/2 at DIS/DIS2. IC3A +IN shares OUT. RV3A terminals share a net. Preserve unusual wiring and unknown switch states.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

31 blocks · 168 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP7](oomp_normalized/presentation/functional_blocks.html#B12) | Timer 1 capacitor | VCAP1 joins C3 to IC1 THR and TRIG. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Timer 1 control | VCC2 is IC1 CV with C1 to ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B14) | Timer 2 control | VCC1 is IC1 CV2 with C2 to ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B15) | External gate | D2 anode reaches the common reset path through D2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B16) | Battery return | Both contacts reach battery negative and circuit ground. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B17) | Battery return | Both contacts reach battery negative and circuit ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B18) | Mixer input | C6 and R6 couple this input to IC3A minus. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Timer 1 output | POT1 reaches IC1 OUT and RV1 wiper. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | Timer 1 resistance | RV1 end A reaches VCAP1 through R3. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B21) | Timer 2 output | POT2 reaches IC1 OUT2 and RV2 wiper. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | Timer 2 resistance | RV2 end A reaches THR2 and TRIG2 through R4. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B23) | Filter feedback | IC3B minus reaches C11 and RV3. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B24) | Filter capacitor node | Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B25) | Filter capacitor node | Both pads share the RV3A net with C12 and C13. RV3A endpoints and wiper share the same node. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B26) | Filter output | FILT-OUT reaches IC3B output and RV4. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B27) | Jack switch | SPK reaches tip switch TSH. Plug state unknown. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B28) | Switched supply | VCC after S6 and D3 supplies the ICs. |
<!-- catalogue-blocks:end -->
