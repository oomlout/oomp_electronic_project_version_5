# audio-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 5 eligible references (20.0%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 6 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | In | Connector_Audio:Jack_3.5mm_CUI_SJ1-3535NG_Horizontal | No supported OOMP component family could be inferred. |
| J3 | Out | Connector_Audio:Jack_3.5mm_CUI_SJ1-3535NG_Horizontal | No supported OOMP component family could be inferred. |
| Q1 | BC327 | Package_TO_SOT_THT:TO-92_Inline | Component family was inferred, but package size was not. |
| R1 | 10K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P7.62mm_Horizontal | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/number42net/sharp-pc1251)


<!-- square:start -->
## Inside the board

[board_pattern_audio](../board_pattern_audio/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Rail bias](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R1 |
| [Transistor](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) | Q1 |
| [Header](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Switch](oomp_normalized/presentation/modules/B4.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | J2 |
| [Switch](oomp_normalized/presentation/modules/B5.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | J3 |

[Source at 92e28c8f1d](https://github.com/number42net/sharp-pc1251/tree/92e28c8f1d70ca00020cbb72837c09e9465a4d36) · [Source manifest](../../config/part_details/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 1 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [number42net/sharp-pc1251](https://github.com/number42net/sharp-pc1251). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/original/upstream/1-README.md) · [2-README.md](../../config/part_details/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/original/upstream/2-README.md)

Hardware notice · [CC-BY-4.0](../../config/part_details/oomp_project_github_number42net_sharp_pc1251_audio_adapter_current/original/working.kicad_pcb#L13) · Board and schematic title blocks.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including Audio In. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
