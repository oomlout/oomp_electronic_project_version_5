# Lancer

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_modos_labs_lancer_pcb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_modos_labs_lancer_pcb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 3 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 3 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J101 | USB_A_Stacked | footprints:USB_A_Wuerth_614008235023_Vertical_Stacked | No supported OOMP component family could be inferred. |
| J102 | Conn_01x04 | footprints:PinHeader_1x04_P1.27mm_Horizontal_Alt | Component family was inferred, but package size was not. |
| J103 | Conn_01x04 | footprints:PinHeader_1x04_P1.27mm_Horizontal_Alt | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Modos-Labs/Lancer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d9885) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_modos_labs_lancer_pcb_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [usb](../../navigation/board_pattern/adapter/usb/README.md) / [example_0011](../board_pattern_adapter_usb/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="pcb modules">](oomp_normalized/presentation/module_square.svg)

[Stacked USB-A ports](#circuit-1) | [Port 1 header](#circuit-2) | [Port 2 header](#circuit-3)

<a name="circuit-1"></a>
### Stacked USB-A ports · J101 · USB_A_Stacked

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Stacked USB-A ports · J101](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d9885&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0402](../functional_block_connector_usb/example/example_0402/README.md) | J101 USB_A_Stacked (unmatched) |

<a name="circuit-2"></a>
### Port 1 header · J103 · 4 pads · 1.27 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Port 1 header · J103](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d9885&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0022](../functional_block_connector_header_power_data/example/example_0022/README.md)<br>J103 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/power_and_data/header/1_27_mm/README.md) | J103 Conn_01x04 (unmatched) |

<a name="circuit-3"></a>
### Port 2 header · J102 · 4 pads · 1.27 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Port 2 header · J102](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4d9885&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0022](../functional_block_connector_header_power_data/example/example_0022/README.md)<br>J102 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/power_and_data/header/1_27_mm/README.md) | J102 Conn_01x04 (unmatched) |

### Circuit diagrams

[Stacked USB-A ports](oomp_normalized/presentation/modules/B1.svg) · [Port 1 header](oomp_normalized/presentation/modules/B2.svg) · [Port 2 header](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at a51afab7bf](https://github.com/Modos-Labs/Lancer/tree/a51afab7bf27e16ed0175bec61a19cfcf4aa7337) · [Source manifest](../../config/part_details/oomp_project_github_modos_labs_lancer_pcb_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [Modos-Labs/Lancer](https://github.com/Modos-Labs/Lancer). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_modos_labs_lancer_pcb_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_modos_labs_lancer_pcb_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The two ports connect directly to separate four-pin headers.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 17 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The headers appear in reverse reference order. Verify polarity before cabling.
<!-- catalogue-blocks:end -->
