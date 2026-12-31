# ap-led8-tht

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 10 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D0 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D1 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D4 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D5 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D6 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| D7 | LED | Monolito:LED_THT__LED_D3.0mm | Component family was inferred, but package size was not. |
| J1 | Conn_01x08_Socket | Monolito:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x08_Socket | Monolito:PinSocket_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/FPGAwars/AP-LED8-THT)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf8471) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0033](../board_pattern_lighting/example/example_0033/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ap-led8-tht modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0947/README.md) |

[Parallel indicator bank](#circuit-1) | [LED inputs](#circuit-2) | [Ground return](#circuit-3)

<a name="circuit-1"></a>
### Parallel indicator bank · D0 · LED

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Parallel indicator bank · D0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf8471&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [parallel](../../navigation/functional_block/indicator/parallel/README.md) / [example_0006](../functional_block_indicator_parallel/example/example_0006/README.md) | D0 LED (unmatched) · D1 LED (unmatched) · D2 LED (unmatched) · D3 LED (unmatched) · D4 LED (unmatched) · D5 LED (unmatched) · D6 LED (unmatched) · D7 LED (unmatched) |

<a name="circuit-2"></a>
### LED inputs · J1 · 8 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LED inputs · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf8471&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [data](../../navigation/functional_block/connector/header/data/README.md) / [example_0004](../functional_block_connector_header_data/example/example_0004/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J1 Conn_01x08_Socket (unmatched) |

<a name="circuit-3"></a>
### Ground return · J2 · 8 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Ground return · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cf8471&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power](../../navigation/functional_block/connector/header/power/README.md) / [example_0004](../functional_block_connector_header_power/example/example_0004/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J2 Conn_01x08_Socket (unmatched) |

### Circuit diagrams

[Parallel indicator bank](oomp_normalized/presentation/modules/B1.svg) · [LED inputs](oomp_normalized/presentation/modules/B2.svg) · [Ground return](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

[Source at 0ff62ddebd](https://github.com/FPGAwars/AP-LED8-THT/tree/0ff62ddebddb4ec5cfa5392d31e163dd16a977e6) · [Source manifest](../../config/part_details/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 10 footprints remain unmatched.

Original design from [FPGAwars/AP-LED8-THT](https://github.com/FPGAwars/AP-LED8-THT). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_fpgawars_ap_led8_tht_ap_led8_tht_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Eight independent inputs drive eight LED positions with a common ground connection.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 32 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

No discrete series resistors are shown in the LED paths. Confirm the intended drive circuitry before use.
<!-- catalogue-blocks:end -->
