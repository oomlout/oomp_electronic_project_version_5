# Hardware/THAT_1206_Breakout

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

OOMP matched **16 of 23 eligible references (69.6%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_470_pico_farad`](https://oom.lt/electronic_capacitor_0603_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3, J4, J5, J7, J8, J9 | 7 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 220uf | PANASONIC_D | Component family was inferred, but package size was not. |
| D1 | 12V | SOD-323 | Component family was inferred, but package size was not. |
| D2 | BAV99 | SOT23-3 | Component family was inferred, but package size was not. |
| D3 | BAV99 | SOT23-3 | Component family was inferred, but package size was not. |
| D4 | 12V | SOD-323 | Component family was inferred, but package size was not. |
| IC1 | THAT1206 | SO08 | No supported OOMP component family could be inferred. |
| J1 | INPUT | AUDIO_JACK_0.25__TRS_PTH_RA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/THAT_1206_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_that_1206_breakout_that_1206_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0052](../board_pattern_audio/example/example_0052/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="THAT 1206 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0886/README.md) |

[Amplifier](#circuit-1) | [Input](#circuit-2) | [Shield link](#circuit-3) | [Audio](#circuit-4) | [Receiver output header](#circuit-5) | [Sleeve return header](#circuit-6)

<a name="circuit-1"></a>
### Amplifier · IC1 · THAT1206

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Amplifier · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [that1206](../../navigation/functional_block/audio/amplifier/that1206/README.md) / [example_0001](../functional_block_audio_amplifier_that1206/example/example_0001/README.md)<br>↳ Local bypass · C5 0.1uF · VCC to GND | IC1 THAT1206 (unmatched) · C4 220uf (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Input · R1 · 100

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Input · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input](../../navigation/functional_block/audio/input/README.md) / [example_0011](../functional_block_audio_input/example/example_0011/README.md) | [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [C1 470pF](https://oom.lt/electronic_capacitor_0603_470_pico_farad) · [C2 470pF](https://oom.lt/electronic_capacitor_0603_470_pico_farad) · [C3 100pF](https://oom.lt/electronic_capacitor_0603_100_pico_farad) · D1 12V (unmatched) · D2 BAV99 (unmatched) · D3 BAV99 (unmatched) · D4 12V (unmatched) |

<a name="circuit-3"></a>
### Shield link · JP1 · GND-JOIN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Shield link · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [shield_link](../../navigation/functional_block/configuration/shield_link/README.md) / [example_0001](../functional_block_configuration_shield_link/example/example_0001/README.md) | JP1 GND-JOIN (unmatched) |

<a name="circuit-4"></a>
### Audio · J1 · INPUT

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Audio · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0054](../functional_block_connector_audio/example/example_0054/README.md) | J1 INPUT (unmatched) |

<a name="circuit-5"></a>
### Receiver output header · J6 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Receiver output header · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2947](../functional_block_connector_header/example/example_2947/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J6 1x4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### Sleeve return header · 7 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Sleeve return header · J9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1683](../functional_block_connector_header/example/example_1683/README.md)<br>J9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J9 Chassis](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Ring input header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2951](../functional_block_connector_header/example/example_2951/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J7 R](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Ring normal header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2952](../functional_block_connector_header/example/example_2952/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J3 RN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Sleeve return header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1679](../functional_block_connector_header/example/example_1679/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J2 S](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Earth normal header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2948](../functional_block_connector_header/example/example_2948/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J5 SN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B11 · Tip input header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2949](../functional_block_connector_header/example/example_2949/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J8 T](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Tip normal header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f73558&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2950](../functional_block_connector_header/example/example_2950/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J4 TN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

R1 feeds IN- from ring. R2 feeds IN+ from tip. The BAV99 pair shares clamp nodes toward both rails. JP1 may join the sleeve to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 55 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B5) | Receiver output | RCV comes from IC1 OUT. VCC, VNEG and GND supply the receiver. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B6) | Sleeve return | J1 EARTH uses GND-ISO. JP1 can tie it to GND. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B7) | Ring input | RING reaches IC1 IN- via R1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | Ring normal | J1 RING-NORM contact depends on jack state. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | Sleeve return | J1 EARTH uses GND-ISO. JP1 can tie it to GND. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B10) | Earth normal | J1 EARTH-NORM contact depends on jack state. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B11) | Tip input | TIP reaches IC1 IN+ via R2. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B12) | Tip normal | J1 TIP-NORM contact depends on jack state. |
<!-- catalogue-blocks:end -->
