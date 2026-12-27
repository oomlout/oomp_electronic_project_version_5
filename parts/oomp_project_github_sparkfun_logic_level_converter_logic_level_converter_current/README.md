# Hardware/Logic_Level_Converter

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

OOMP matched **12 of 12 eligible references (100.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R6, R7, R8 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R9 | 2 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Logic_Level_Converter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_logic_level_converter_logic_level_converter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [level_translation](../../navigation/board_pattern/interface/level_translation/README.md) / [sparkfun](../../navigation/board_pattern/interface/level_translation/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Logic Level Converter modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Connector](#connector-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Channel 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_8acd85](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_8acd85/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Channel 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_8acd85_b2](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_8acd85_b2/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · RX divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [sparkfun](../../navigation/functional_block/level_translation/divider/sparkfun/README.md) / [spar_8acd85](../../navigation/functional_block/level_translation/divider/sparkfun/spar_8acd85/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B4 · RX divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [divider](../../navigation/functional_block/level_translation/divider/README.md) / [sparkfun](../../navigation/functional_block/level_translation/divider/sparkfun/README.md) / [spar_8acd85_b4](../../navigation/functional_block/level_translation/divider/sparkfun/spar_8acd85_b4/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R9 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8acd85](../../navigation/functional_block/connector/header/sparkfun/spar_8acd85/README.md) | [JP1 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8acd85&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8acd85_b6](../../navigation/functional_block/connector/header/sparkfun/spar_8acd85_b6/README.md) | [JP2 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two TX paths use BSS138 devices. Each RX path uses a 10K series resistor with 20K from the LV tap to ground.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 34 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
