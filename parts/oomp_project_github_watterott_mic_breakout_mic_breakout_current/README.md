# Mic-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_mic_breakout_mic_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_mic_breakout_mic_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 15 eligible references (66.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_100_pico_farad`](https://oom.lt/electronic_capacitor_0402_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | MAX4465 | SOT23-5 | No supported OOMP component family could be inferred. |
| J1 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| J2 | JST_PH_3S3B-PH-SM4-TB | JST_S3B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| MIC1 | CMA-4544PF | CMA-4544PF | No supported OOMP component family could be inferred. |
| R7 | 100k | POT_EVM3Y | PCB pad count or mounting type conflicts with the inferred part. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/Mic-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6abecb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_mic_breakout_mic_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [microphone](../../navigation/board_pattern/audio/microphone/README.md) / [example_0010](../board_pattern_audio_microphone/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Mic-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0944/README.md) |

[Electret capsule](#circuit-1) | [MAX4465 preamp](#circuit-2) | [Analog output](#circuit-3)

<a name="circuit-1"></a>
### Electret capsule · MIC1 · CMA-4544PF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Electret capsule · MIC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6abecb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [microphone](../../navigation/functional_block/audio/microphone/README.md) / [example_0038](../functional_block_audio_microphone/example/example_0038/README.md) | MIC1 CMA-4544PF (unmatched) · [R1 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R2 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10n](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |

<a name="circuit-2"></a>
### MAX4465 preamp · IC1 · MAX4465

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MAX4465 preamp · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6abecb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [preamplifier](../../navigation/functional_block/audio/preamplifier/README.md) / [example_0001](../functional_block_audio_preamplifier/example/example_0001/README.md)<br>↳ Local bypass · C5 100n · VCC to GND | IC1 MAX4465 (unmatched) · [R3 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · [R4 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · R7 100k (unmatched) · [C3 1u](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C4 100p](https://oom.lt/electronic_capacitor_0402_100_pico_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Analog output · J1 · 3 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Analog output · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6abecb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0059](../functional_block_connector_header_power_data/example/example_0059/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [ph](../../navigation/functional_block/connector/unclassified/jst/ph/README.md) / [2_mm](../../navigation/functional_block/connector/unclassified/jst/ph/2_mm/README.md) | J1 MA03-1 (unmatched) · J2 JST_PH_3S3B-PH-SM4-TB (unmatched) |

### Circuit diagrams

[Electret capsule](oomp_normalized/presentation/modules/B1.svg) · [MAX4465 preamp](oomp_normalized/presentation/modules/B2.svg) · [Analog output](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

[Source at 5b1333cee8](https://github.com/watterott/Mic-Breakout/tree/5b1333cee8991a8b8d82509470124f5abcb0c225) · [Source manifest](../../config/part_details/oomp_project_github_watterott_mic_breakout_mic_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 10 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [watterott/Mic-Breakout](https://github.com/watterott/Mic-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_mic_breakout_mic_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A biased electret microphone drives a MAX4465 preamplifier with parallel output connectors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm gain and supply limits before use.
<!-- catalogue-blocks:end -->
