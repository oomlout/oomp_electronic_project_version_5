# ledboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_justbuchanan_oasis_ledboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_justbuchanan_oasis_ledboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **5 of 11 eligible references (45.5%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 0 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3, H4, H5 | 5 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED_Pad | lib:LED_XTEAWT-00-0000-000000F51 | Component family was inferred, but package size was not. |
| D2 | LED_Pad | lib:LED_XTEAWT-00-0000-000000F51 | Component family was inferred, but package size was not. |
| D3 | LED_Pad | lib:LED_XTEAWT-00-0000-000000F51 | Component family was inferred, but package size was not. |
| D4 | LED_Pad | lib:LED_XTEAWT-00-0000-000000F51 | Component family was inferred, but package size was not. |
| D5 | LED_Pad | lib:LED_XTEAWT-00-0000-000000F51 | Component family was inferred, but package size was not. |
| J1 | Conn_01x02 | lib:wire2board_smt_justin | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/justbuchanan/oasis)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=953fb7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_justbuchanan_oasis_ledboard_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0034](../board_pattern_lighting/example/example_0034/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ledboard modules">](oomp_normalized/presentation/module_square.svg)

[LED power input](#circuit-1) | [Five series LEDs](#circuit-2)

<a name="circuit-1"></a>
### LED power input · J1 · 2 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LED power input · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=953fb7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0052](../functional_block_connector_power/example/example_0052/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | J1 Conn_01x02 (unmatched) |

<a name="circuit-2"></a>
### Five series LEDs · D1 · LED_Pad

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Five series LEDs · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=953fb7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_string](../../navigation/functional_block/lighting/led_string/README.md) / [example_0001](../functional_block_lighting_led_string/example/example_0001/README.md) | D1 LED_Pad (unmatched) · D2 LED_Pad (unmatched) · D3 LED_Pad (unmatched) · D4 LED_Pad (unmatched) · D5 LED_Pad (unmatched) |

### Circuit diagrams

[LED power input](oomp_normalized/presentation/modules/B1.svg) · [Five series LEDs](oomp_normalized/presentation/modules/B2.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 8ef01f9a20](https://github.com/justbuchanan/oasis/tree/8ef01f9a2030bda29e12ec7317bae7ea9cbf4ac6) · [Source manifest](../../config/part_details/oomp_project_github_justbuchanan_oasis_ledboard_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [justbuchanan/oasis](https://github.com/justbuchanan/oasis). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_justbuchanan_oasis_ledboard_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_justbuchanan_oasis_ledboard_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_justbuchanan_oasis_ledboard_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A five-LED string runs directly between the two connector terminals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 17 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

No on-board current regulator is shown. Confirm the external driver and the connection of the separate LED pads.
<!-- catalogue-blocks:end -->
