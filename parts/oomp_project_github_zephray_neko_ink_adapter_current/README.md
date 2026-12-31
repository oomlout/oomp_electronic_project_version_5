# adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zephray_neko_ink_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zephray_neko_ink_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 9 eligible references (77.8%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C8, C9, C10, C11, C12, C13, C14 | 7 | [`electronic_capacitor_0402_220_nano_farad`](https://oom.lt/electronic_capacitor_0402_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | FH12-40S-0.5SH | footprints:Hirose_FH12-40S-0.5SH_1x40-1MP_P0.50mm_Horizontal_Reversed | Component family was inferred, but package size was not. |
| J2 | FH34S-34S-0.5SH(50) | Connector_FFC-FPC:Hirose_FH12-34S-0.5SH_1x34-1MP_P0.50mm_Horizontal | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/zephray/NekoInk)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d96261) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_zephray_neko_ink_adapter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [display](../../navigation/board_pattern/adapter/display/README.md) / [example_0005](../board_pattern_adapter_display/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="adapter modules">](oomp_normalized/presentation/module_square.svg)

[40-contact flex](#circuit-1) | [34-contact flex](#circuit-2) | [Display rail bypass](#circuit-3)

<a name="circuit-1"></a>
### 40-contact flex · J1 · FH12-40S-0.5SH

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 40-contact flex · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d96261&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0037](../functional_block_connector_flex/example/example_0037/README.md) | J1 FH12-40S-0.5SH (unmatched) |

<a name="circuit-2"></a>
### 34-contact flex · J2 · FH34S-34S-0.5SH(50)

| Circuit and taxonomy | Components |
|---|---|
| [B2 · 34-contact flex · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d96261&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0038](../functional_block_connector_flex/example/example_0038/README.md) | J2 FH34S-34S-0.5SH(50) (unmatched) |

<a name="circuit-3"></a>
### Display rail bypass · C8 · 220nF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Display rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d96261&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1484](../functional_block_power_supply_bypass/example/example_1484/README.md) | [C8 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C9 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C10 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C11 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C12 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C13 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C14 220nF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) |

### Circuit diagrams

[40-contact flex](oomp_normalized/presentation/modules/B1.svg) · [34-contact flex](oomp_normalized/presentation/modules/B2.svg) · [Display rail bypass](oomp_normalized/presentation/modules/B3.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Source at 9bb86a9f21](https://github.com/zephray/NekoInk/tree/9bb86a9f21bbe98f1e5dd090bf5172e57ec50cf3) · [Source manifest](../../config/part_details/oomp_project_github_zephray_neko_ink_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 7 placements, 0 missing models and 0 placements to review. 2 footprints remain unmatched.

Original design from [zephray/NekoInk](https://github.com/zephray/NekoInk). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_zephray_neko_ink_adapter_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_zephray_neko_ink_adapter_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The NekoInk adapter maps a 40-contact flex to a 34-contact display connector with eight common data lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 90 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

ED8 through ED15 do not reach J2. Check panel supply requirements and flex orientation.
<!-- catalogue-blocks:end -->
