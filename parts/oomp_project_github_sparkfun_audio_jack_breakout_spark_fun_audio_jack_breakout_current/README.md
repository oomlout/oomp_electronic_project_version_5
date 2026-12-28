# Hardware/SparkFun_Audio_Jack_Breakout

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

OOMP matched **1 of 2 eligible references (50.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 2 other references. The PCB contains 3 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | AUDIO-JACK | AUDIO-JACK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Audio_Jack_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fec50) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_audio_jack_breakout_spark_fun_audio_jack_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [example_0004](../board_pattern_adapter/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Audio Jack Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#circuit-1) | [Audio jack contacts header](#circuit-2)

<a name="circuit-1"></a>
### Audio · U1 · AUDIO-JACK

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Audio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fec50&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [audio](../../navigation/functional_block/connector/audio/README.md) / [example_0042](../functional_block_connector_audio/example/example_0042/README.md) | U1 AUDIO-JACK (unmatched) |

<a name="circuit-2"></a>
### Audio jack contacts header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Audio jack contacts header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7fec50&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2179](../functional_block_connector_header/example/example_2179/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Passive ring, tip and separate switch contacts. No RC branches as used on f00eb8.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 10 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B2) | Audio jack contacts | Pins 1–5 map to sleeve, ring, ring switch, tip switch and tip. Plug state is unknown. |
<!-- catalogue-blocks:end -->
