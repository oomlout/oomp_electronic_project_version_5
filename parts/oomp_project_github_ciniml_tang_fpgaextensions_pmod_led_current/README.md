# Pmod_LED

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 10 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D2 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D3 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D4 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D5 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D6 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D7 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| D8 | RED | local:LED_D3.0mm | Component family was inferred, but package size was not. |
| J1 | Conn_02x06_Top_Bottom | local:Conn_Pmod_Spec_B_Thin | Component family was inferred, but package size was not. |
| J2 | Conn_02x06_Top_Bottom | local:Conn_Pmod_Spec_D_Thin | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ciniml/TangFPGAExtensions)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbc53e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [example_0032](../board_pattern_lighting/example/example_0032/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Pmod_LED modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0948/README.md) |

[Pmod connections](#circuit-1) | [Eight red indicators](#circuit-2)

<a name="circuit-1"></a>
### Pmod connections · J1 · 2 × 6 · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pmod connections · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbc53e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0026](../functional_block_connector_header_gpio/example/example_0026/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J1 Conn_02x06_Top_Bottom (unmatched) · J2 Conn_02x06_Top_Bottom (unmatched) |

<a name="circuit-2"></a>
### Eight red indicators · D1 · RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Eight red indicators · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbc53e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [parallel](../../navigation/functional_block/indicator/parallel/README.md) / [example_0004](../functional_block_indicator_parallel/example/example_0004/README.md) | D1 RED (unmatched) · D2 RED (unmatched) · D3 RED (unmatched) · D4 RED (unmatched) · D5 RED (unmatched) · D6 RED (unmatched) · D7 RED (unmatched) · D8 RED (unmatched) |

### Circuit diagrams

[Pmod connections](oomp_normalized/presentation/modules/B1.svg) · [Eight red indicators](oomp_normalized/presentation/modules/B2.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

[Source at cf3a0a24f4](https://github.com/ciniml/TangFPGAExtensions/tree/cf3a0a24f4ba0d2c8bc04727dd733bd667ef0a64) · [Source manifest](../../config/part_details/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 10 footprints remain unmatched.

Original design from [ciniml/TangFPGAExtensions](https://github.com/ciniml/TangFPGAExtensions). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_ciniml_tang_fpgaextensions_pmod_led_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The two Pmod headers connect eight independent signals to a parallel bank of red LEDs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 40 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

No external current-limiting resistors are shown. Confirm device and driver requirements before use.
<!-- catalogue-blocks:end -->
