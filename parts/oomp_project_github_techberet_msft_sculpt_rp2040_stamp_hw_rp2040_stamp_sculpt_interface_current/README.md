# rp2040_stamp_sculpt_interface

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 8 eligible references (62.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_1206_5100_ohm`](https://oom.lt/electronic_resistor_1206_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB4110GFA | connector:USB4110_GF_A | No supported OOMP component family could be inferred. |
| J2 | S5B-PH-SM4-TB | connector:S5B_PH_SM4_TB | No supported OOMP component family could be inferred. |
| S1 | TS-1187A-B-A-B | button:TS_1187A_B_A_B | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/techberet/msft_sculpt_rp2040_stamp_hw)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad5796) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [usb](../../navigation/board_pattern/adapter/usb/README.md) / [example_0015](../board_pattern_adapter_usb/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="rp2040_stamp_sculpt_interface modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0374/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0286/README.md) |

[USB-C receptacle](#circuit-1) | [Five-pin module lead](#circuit-2) | [Boot button](#circuit-3)

<a name="circuit-1"></a>
### USB-C receptacle · J1 · USB4110GFA

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C receptacle · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad5796&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0027](../functional_block_connector_usb_type_c/example/example_0027/README.md) | J1 USB4110GFA (unmatched) · [R1 5.1K](https://oom.lt/electronic_resistor_1206_5100_ohm) · [R2 5.1K](https://oom.lt/electronic_resistor_1206_5100_ohm) |

<a name="circuit-2"></a>
### Five-pin module lead · J2 · S5B-PH-SM4-TB

JST covers several connector series.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Five-pin module lead · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad5796&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0144](../functional_block_connector_jst/example/example_0144/README.md) | J2 S5B-PH-SM4-TB (unmatched) |

<a name="circuit-3"></a>
### Boot button · S1 · TS-1187A-B-A-B

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Boot button · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ad5796&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [button](../../navigation/functional_block/input/button/README.md) / [example_0003](../functional_block_input_button/example/example_0003/README.md) | S1 TS-1187A-B-A-B (unmatched) |

### Circuit diagrams

[USB-C receptacle](oomp_normalized/presentation/modules/B1.svg) · [Five-pin module lead](oomp_normalized/presentation/modules/B2.svg) · [Boot button](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 56b358b9d3](https://github.com/techberet/msft_sculpt_rp2040_stamp_hw/tree/56b358b9d32ce7f8c3a6cc3b9eee0cca4aea336f) · [Source manifest](../../config/part_details/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [techberet/msft_sculpt_rp2040_stamp_hw](https://github.com/techberet/msft_sculpt_rp2040_stamp_hw). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_techberet_msft_sculpt_rp2040_stamp_hw_rp2040_stamp_sculpt_interface_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The USB-C interface carries USB and a boot selection switch to a separate module.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 29 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The RP2040 is external. Check the mating cable pin order.
<!-- catalogue-blocks:end -->
