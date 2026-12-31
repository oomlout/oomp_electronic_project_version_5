# simple-audio-out

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **1 of 10 eligible references (10.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 470uF | Capacitor_THT:CP_Radial_D10.0mm_P3.80mm | Component family was inferred, but package size was not. |
| H1 | 3.5 mm | holes:MountingHole_3.5mm_room_1.5mm | Component family was inferred, but package size was not. |
| H2 | 3.5 mm | MountingHole:MountingHole_3.5mm | Component family was inferred, but package size was not. |
| H3 | 3.5 mm | holes:MountingHole_3.5mm_room_1.5mm | Component family was inferred, but package size was not. |
| H4 | 3.5 mm | MountingHole:MountingHole_3.5mm | Component family was inferred, but package size was not. |
| LS1 | 4 | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Horizontal | No supported OOMP component family could be inferred. |
| Q1 | 2N3904 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| R1 | 330 | commons-passives_THT:Passive_THT_resistor_W2.54mm_L10.16mm | Component family was inferred, but package size was not. |
| RV1 | 50K | Potentiometer_THT:Potentiometer_Runtron_RM-065_Vertical | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/sporniket/simple-audio-out)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=919c06) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [amplifier](../../navigation/board_pattern/audio/amplifier/README.md) / [example_0012](../board_pattern_audio_amplifier/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="simple-audio-out modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [Analog audio](../interface_audio_analog/example/example_0009/README.md) |

[Audio and power](#circuit-1) | [2N3904 output stage](#circuit-2) | [Speaker coupling](#circuit-3)

<a name="circuit-1"></a>
### Audio and power · J1 · 4 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Audio and power · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=919c06&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0030](../functional_block_connector_header_power_data/example/example_0030/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [J1 Conn_01x04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### 2N3904 output stage · Q1 · 2N3904

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 2N3904 output stage · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=919c06&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [amplifier](../../navigation/functional_block/audio/amplifier/README.md) / [example_0060](../functional_block_audio_amplifier/example/example_0060/README.md) | Q1 2N3904 (unmatched) · R1 330 (unmatched) · RV1 50K (unmatched) |

<a name="circuit-3"></a>
### Speaker coupling · LS1 · 4

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Speaker coupling · LS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=919c06&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [speaker](../../navigation/functional_block/audio/speaker/README.md) / [example_0013](../functional_block_audio_speaker/example/example_0013/README.md) | LS1 4 (unmatched) · C1 470uF (unmatched) |

### Circuit diagrams

[Audio and power](oomp_normalized/presentation/modules/B1.svg) · [2N3904 output stage](oomp_normalized/presentation/modules/B2.svg) · [Speaker coupling](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Analog audio](oomp_normalized/presentation/classifications/interface_audio_analog.svg)

[Source at 2ea4e22dd3](https://github.com/sporniket/simple-audio-out/tree/2ea4e22dd3aeed6c869311e61b8642d6eb3de2d6) · [Source manifest](../../config/part_details/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 1 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [sporniket/simple-audio-out](https://github.com/sporniket/simple-audio-out). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_sporniket_simple_audio_out_simple_audio_out_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A single-transistor stage drives a capacitor-coupled speaker.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 16 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The speaker load, input bias and output capability need independent checks.
<!-- catalogue-blocks:end -->
