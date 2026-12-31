# Open2327RomAdapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sukko_pera_open2327_rom_adapter_open2327_rom_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sukko_pera_open2327_rom_adapter_open2327_rom_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **4 of 7 eligible references (57.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| P1 | Conn_01x04 | Open2327RomAdapter:Solderable_PinHeader_1x04 | No supported OOMP component family could be inferred. |
| U1 | 2364_SOCKET | Open2327RomAdapter:DIP-24_W15.24mm-Notch | No supported OOMP component family could be inferred. |
| U2 | 27128 | Open2327RomAdapter:DIP-28_W15.24mm-Notch | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/SukkoPera/Open2327RomAdapter)


<!-- square:start -->
## Inside the board

[board_pattern_adapter](../board_pattern_adapter/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Rail bias](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R1 |
| [Rail bias](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R2 |
| [Rail bias](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R3 |
| [Rail bias](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R4 |
| [Strap](oomp_normalized/presentation/modules/B5.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) | JP1 |
| [Header](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | P1 |
| [Contact](oomp_normalized/presentation/modules/B7.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) | J1 |
| [Device](oomp_normalized/presentation/modules/B8.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U1 |
| [Device](oomp_normalized/presentation/modules/B9.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U2 |

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at c1849f90e3](https://github.com/SukkoPera/Open2327RomAdapter/tree/c1849f90e358ba46dee1fd8e63eb20243b13f580) · [Source manifest](../../config/part_details/oomp_project_github_sukko_pera_open2327_rom_adapter_open2327_rom_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [SukkoPera/Open2327RomAdapter](https://github.com/SukkoPera/Open2327RomAdapter). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_sukko_pera_open2327_rom_adapter_open2327_rom_adapter_current/original/upstream/1-README.md)

Hardware notice · [CERN-OHL-1.2](../../config/part_details/oomp_project_github_sukko_pera_open2327_rom_adapter_open2327_rom_adapter_current/original/upstream/1-README.md#L51) · Adapter hardware and both title blocks.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including CONN_A12. Preliminary roles from component identifiers, pad groups and placement. P99 — OSHW logo artwork with no conductive pads.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
