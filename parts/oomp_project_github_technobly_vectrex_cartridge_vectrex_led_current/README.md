# vectrex-led

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **3 of 5 eligible references (60.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2 | 2 | [`electronic_resistor_0805_150_ohm`](https://oom.lt/electronic_resistor_0805_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_200_ohm`](https://oom.lt/electronic_resistor_0805_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | ASMB-MTB0-0A3A2 | vectrex-cartridge:LED_Avago_PLCC4_3.2x2.8mm_CW | Component family was inferred, but package size was not. |
| SW1 | SW_DIP_x03 | Button_Switch_SMD:SW_DIP_SPSTx03_Slide_6.7x9.18mm_W8.61mm_P2.54mm_LowProfile | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/technobly/vectrex-cartridge)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fe01d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [rgb](../../navigation/board_pattern/lighting/rgb/README.md) / [example_0004](../board_pattern_lighting_rgb/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="vectrex-led modules">](oomp_normalized/presentation/module_square.svg)

[RGB LED](#circuit-1) | [Colour switches](#circuit-2) | [Mounts and test pads](#circuit-3)

<a name="circuit-1"></a>
### RGB LED · D1 · ASMB-MTB0-0A3A2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RGB LED · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fe01d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [led](../../navigation/functional_block/indicator/led/README.md) / [rgb](../../navigation/functional_block/indicator/led/rgb/README.md) / [example_0001](../functional_block_indicator_led_rgb/example/example_0001/README.md) | D1 ASMB-MTB0-0A3A2 (unmatched) · [R1 220 0805](https://oom.lt/electronic_resistor_0805_150_ohm) · [R2 220 0805](https://oom.lt/electronic_resistor_0805_150_ohm) · [R3 150 0805](https://oom.lt/electronic_resistor_0805_200_ohm) |

<a name="circuit-2"></a>
### Colour switches · SW1 · SW_DIP_x03

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Colour switches · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fe01d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0761](../functional_block_input_switch/example/example_0761/README.md) | SW1 SW_DIP_x03 (unmatched) |

<a name="circuit-3"></a>
### Mounts and test pads · H1 · MountingHole_Pad

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mounts and test pads · H1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4fe01d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0064](../functional_block_connector_power/example/example_0064/README.md) | H1 MountingHole_Pad (unmatched) · H2 MountingHole_Pad (unmatched) · TP1 TestPoint (unmatched) · TP2 TestPoint (unmatched) |

### Circuit diagrams

[RGB LED](oomp_normalized/presentation/modules/B1.svg) · [Colour switches](oomp_normalized/presentation/modules/B2.svg) · [Mounts and test pads](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 016194662e](https://github.com/technobly/vectrex-cartridge/tree/016194662e50c399f1d85521c91e988dcc1d4074) · [Source manifest](../../config/part_details/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 3 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [technobly/vectrex-cartridge](https://github.com/technobly/vectrex-cartridge). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_technobly_vectrex_cartridge_vectrex_led_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A three-position DIP switch independently selects the LED colour channels.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 20 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The mounting pads carry opposite rails. Verify the hardware will keep them isolated.
<!-- catalogue-blocks:end -->
