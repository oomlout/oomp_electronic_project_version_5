# Level-Shifter-4_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_level_shifter_level_shifter_4_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_level_shifter_level_shifter_4_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 14 eligible references (57.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R4, R5, R6, R7, R8 | 8 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| J2 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| J3 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| J4 | MA03-1 | MA03-1 | No supported OOMP component family could be inferred. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T2 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/Level-Shifter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c9375) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_level_shifter_level_shifter_4_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [level_translation](../../navigation/board_pattern/interface/level_translation/README.md) / [example_0015](../board_pattern_interface_level_translation/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Level-Shifter-4_v11 modules">](oomp_normalized/presentation/module_square.svg)

[Channels 1 and 2](#circuit-1) | [Channels 3 and 4](#circuit-2) | [Low-voltage headers](#circuit-3) | [High-voltage headers](#circuit-4)

<a name="circuit-1"></a>
### Channels 1 and 2 · T1 · BSS138PS

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Channels 1 and 2 · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c9375&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0012](../functional_block_level_translation_mosfet/example/example_0012/README.md) | T1 BSS138PS (unmatched) · [R1 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R2 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R3 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-2"></a>
### Channels 3 and 4 · T2 · BSS138PS

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Channels 3 and 4 · T2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c9375&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0012](../functional_block_level_translation_mosfet/example/example_0012/README.md) | T2 BSS138PS (unmatched) · [R5 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R6 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R7 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R8 4k7](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-3"></a>
### Low-voltage headers · J1 · 3 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Low-voltage headers · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c9375&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0057](../functional_block_connector_header_power_data/example/example_0057/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J1 MA03-1 (unmatched) · J3 MA03-1 (unmatched) |

<a name="circuit-4"></a>
### High-voltage headers · J2 · 3 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · High-voltage headers · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c9375&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0057](../functional_block_connector_header_power_data/example/example_0057/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J2 MA03-1 (unmatched) · J4 MA03-1 (unmatched) |

### Circuit diagrams

[Channels 1 and 2](oomp_normalized/presentation/modules/B1.svg) · [Channels 3 and 4](oomp_normalized/presentation/modules/B2.svg) · [Low-voltage headers](oomp_normalized/presentation/modules/B3.svg) · [High-voltage headers](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at aa8dfeb2c2](https://github.com/watterott/Level-Shifter/tree/aa8dfeb2c28711c1f9270067298873cb375cc844) · [Source manifest](../../config/part_details/oomp_project_github_watterott_level_shifter_level_shifter_4_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 8 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [watterott/Level-Shifter](https://github.com/watterott/Level-Shifter). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_level_shifter_level_shifter_4_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two dual BSS138PS packages translate four signal channels between two voltage domains.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Each three-pin bank carries two signals and a rail. Check the common ground connection externally.
<!-- catalogue-blocks:end -->
