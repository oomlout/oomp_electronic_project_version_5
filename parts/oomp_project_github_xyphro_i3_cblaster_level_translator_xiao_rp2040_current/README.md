# LevelTranslatorXiaoRp2040

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_xyphro_i3_cblaster_level_translator_xiao_rp2040_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_xyphro_i3_cblaster_level_translator_xiao_rp2040_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **11 of 15 eligible references (73.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| R5 | 210k | Resistor_SMD:R_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | MOUDLE-SEEEDUINO-XIAO | Library:MOUDLE14P-SMD-2.54-21X17.8MM | No supported OOMP component family could be inferred. |
| U2 | LSF0102 | Library:SOP50P310X90-8N | No supported OOMP component family could be inferred. |
| U3 | NCA9700 | Package_SO:VSSOP-8_3.0x3.0mm_P0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/xyphro/I3CBlaster)


<!-- square:start -->
## Inside the board

[board_pattern_interface_level_translation](../board_pattern_interface_level_translation/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [XIAO module](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_module](../functional_block_controller_module/README.md) | U1, R6, R7 |
| [LSF0102 translator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_interface_level_translation](../functional_block_interface_level_translation/README.md) | U2, R1, R2, R3, R4, R5, C1 |
| [NCA9700 SDA branch](oomp_normalized/presentation/modules/B3.svg) | [functional_block_interface_i2c](../functional_block_interface_i2c/README.md) | U3, R10 |
| [External I²C ports](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_i2c_header](../functional_block_connector_i2c_header/README.md) | J1, J2, C2, C3 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at 0cdb780624](https://github.com/xyphro/I3CBlaster/tree/0cdb7806241fa16159dd8f06cc8544ebf207af01) · [Source manifest](../../config/part_details/oomp_project_github_xyphro_i3_cblaster_level_translator_xiao_rp2040_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [xyphro/I3CBlaster](https://github.com/xyphro/I3CBlaster). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_xyphro_i3_cblaster_level_translator_xiao_rp2040_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_xyphro_i3_cblaster_level_translator_xiao_rp2040_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The XIAO interface translates a two-wire bus to a separate VIO rail and adds a controlled SDA branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the actual XIAO variant and external supply. The module value alone does not identify its processor.
<!-- catalogue-blocks:end -->
