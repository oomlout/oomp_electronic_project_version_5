# Hardware/Papilio-Audio_Wing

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

OOMP matched **10 of 12 eligible references (83.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0402_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0402_3300_ohm`](https://oom.lt/electronic_resistor_0402_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AJ1 | AUDIO-JACK2SMD | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |
| AJ2 | AUDIO-JACK2SMD | AUDIO-JACK-3.5MM-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Papilio_Audio_Wing)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00eb8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_papilio_audio_wing_papilio_audio_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [example_0048](../board_pattern_audio/example/example_0048/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Papilio Audio Wing modules">](oomp_normalized/presentation/module_square.svg)

[Filtered jack](#circuit-1) | [Power header](#circuit-2) | [Dual jack and sense header](#circuit-3)

<a name="circuit-1"></a>
### Filtered jack · 2 × AUDIO-JACK2SMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Filtered jack · AJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00eb8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0052](../functional_block_connector_audio/example/example_0052/README.md) | AJ1 AUDIO-JACK2SMD (unmatched) · [R1 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) · [R2 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) · [C1 4.7nF](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) · [C2 4.7nF](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) |
| [B2 · Filtered jack · AJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00eb8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0053](../functional_block_connector_audio/example/example_0053/README.md) | AJ2 AUDIO-JACK2SMD (unmatched) · [R3 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) · [R4 3.3k](https://oom.lt/electronic_resistor_0402_3300_ohm) · [C3 4.7nF](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) · [C4 4.7nF](https://oom.lt/electronic_capacitor_0402_4_7_nano_farad) |

<a name="circuit-2"></a>
### Power header · JP1 · 4 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00eb8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2901](../functional_block_connector_header/example/example_2901/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-3"></a>
### Dual jack and sense header · JP2 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Dual jack and sense header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f00eb8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2902](../functional_block_connector_header/example/example_2902/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two jacks with grounded sleeves. RSH maps to A1SEN or A2SEN, both tip switches are unconnected. JP1.3 is a 3.3V singleton.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Sleeve return and spare rail | Pin 1 reaches both jack sleeves. Pin 3 is labelled 3.3V with no peer. Pins 2 and 4 are open. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B4) | Dual jack and sense | A1± and A2± reach ring and tip via separate RC branches. A1SEN and A2SEN reach ring switches. |
<!-- catalogue-blocks:end -->
