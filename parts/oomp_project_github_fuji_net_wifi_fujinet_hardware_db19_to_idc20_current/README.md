# db19-to-idc20

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 2 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 6 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | DB19_Plug | Tersteeg:DSUB-19_Male_Vertical_P2.77x2.84mm_Narrow_MountingHoles_Full_Pins | No supported OOMP component family could be inferred. |
| J2 | IDC-20 | Connector_IDC:IDC-Header_2x10_P2.54mm_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/FujiNetWIFI/fujinet-hardware)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3dcc4c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [floppy](../../navigation/board_pattern/adapter/floppy/README.md) / [example_0002](../board_pattern_adapter_floppy/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="db19-to-idc20 modules">](oomp_normalized/presentation/module_square.svg)

[Apple II DB-19 plug](#circuit-1) | [IDC-20 interface](#circuit-2) | [Rail and drive selection](#circuit-3)

<a name="circuit-1"></a>
### Apple II DB-19 plug · J1 · DB19_Plug

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Apple II DB-19 plug · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3dcc4c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [example_0001](../functional_block_connector_data/example/example_0001/README.md) | J1 DB19_Plug (unmatched) |

<a name="circuit-2"></a>
### IDC-20 interface · J2 · 2 × 10 · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · IDC-20 interface · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3dcc4c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0008](../functional_block_connector_header_power_data/example/example_0008/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J2 IDC-20 (unmatched) |

<a name="circuit-3"></a>
### Rail and drive selection · JP1 · -12V

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail and drive selection · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3dcc4c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [jumper](../../navigation/functional_block/configuration/jumper/README.md) / [example_0001](../functional_block_configuration_jumper/example/example_0001/README.md) | JP1 -12V (unmatched) · JP2 12V (unmatched) · JP4 PIN17 (unmatched) · TP1 DRV2 (unmatched) |

### Circuit diagrams

[Apple II DB-19 plug](oomp_normalized/presentation/modules/B1.svg) · [IDC-20 interface](oomp_normalized/presentation/modules/B2.svg) · [Rail and drive selection](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 95c7f020ad](https://github.com/FujiNetWIFI/fujinet-hardware/tree/95c7f020ad2233258f1ecb03b7601654fa2f53b7) · [Source manifest](../../config/part_details/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [FujiNetWIFI/fujinet-hardware](https://github.com/FujiNetWIFI/fujinet-hardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/original/upstream/1-README.md) · [2-README.md](../../config/part_details/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/original/upstream/2-README.md) · [3-LICENSE](../../config/part_details/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/original/upstream/3-LICENSE) · [4-README.md](../../config/part_details/oomp_project_github_fuji_net_wifi_fujinet_hardware_db19_to_idc20_current/original/upstream/4-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The Apple II floppy adapter maps DB-19 signals to an IDC ribbon connector with configurable auxiliary connections.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify jumper positions and cable orientation. The three return nets have distinct names.
<!-- catalogue-blocks:end -->
