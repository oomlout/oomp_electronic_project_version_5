# cardspansion-rpi

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 4 eligible references (50.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 4 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_510_ohm`](https://oom.lt/electronic_resistor_0805_510_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | M2-E 2230 | M2-2230-E:M2-2230-E | No supported OOMP component family could be inferred. |
| U1 | RP2350-Tiny | RP2350-Tiny:RP2350-Tiny | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/XyrusB2010/Cardspansion)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a3451) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [rp2350](../../navigation/board_pattern/mcu/rp2350/README.md) / [example_0005](../board_pattern_mcu_rp2350/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="cardspansion-rpi modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SWD](../interface_programming_swd/example/example_0162/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0855/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0954/README.md) |

[RP2350-Tiny module](#circuit-1) | [M.2 E-key contact bank](#circuit-2) | [Power indicator](#circuit-3)

<a name="circuit-1"></a>
### RP2350-Tiny module · U1 · RP2350-Tiny

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RP2350-Tiny module · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a3451&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [rp2350](../../navigation/functional_block/controller/rp2350/README.md) / [example_0001](../functional_block_controller_rp2350/example/example_0001/README.md) | U1 RP2350-Tiny (unmatched) |

<a name="circuit-2"></a>
### M.2 E-key contact bank · J1 · M2-E 2230

| Circuit and taxonomy | Components |
|---|---|
| [B2 · M.2 E-key contact bank · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a3451&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [card_edge](../../navigation/functional_block/connector/card_edge/README.md) / [example_0009](../functional_block_connector_card_edge/example/example_0009/README.md) | J1 M2-E 2230 (unmatched) |

<a name="circuit-3"></a>
### Power indicator · D1 · PWR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9a3451&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [led](../../navigation/functional_block/indicator/led/README.md) / [example_0004](../functional_block_indicator_led/example/example_0004/README.md) | [D1 PWR](https://oom.lt/electronic_led_0805) · [R1 510](https://oom.lt/electronic_resistor_0805_510_ohm) |

### Circuit diagrams

[RP2350-Tiny module](oomp_normalized/presentation/modules/B1.svg) · [M.2 E-key contact bank](oomp_normalized/presentation/modules/B2.svg) · [Power indicator](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

[Source at 9cd0fa4c61](https://github.com/XyrusB2010/Cardspansion/tree/9cd0fa4c6193bb971d52da847b3fda167a75971c) · [Source manifest](../../config/part_details/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [XyrusB2010/Cardspansion](https://github.com/XyrusB2010/Cardspansion). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_xyrus_b2010_cardspansion_cardspansion_rpi_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An RP2350-Tiny module exposes several buses through an M.2 edge connector.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 107 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the intended host pinout. The connector shape alone does not establish interface compatibility.
<!-- catalogue-blocks:end -->
