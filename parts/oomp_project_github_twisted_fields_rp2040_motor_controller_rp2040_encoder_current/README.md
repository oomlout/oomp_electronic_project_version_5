# rp2040_encoder

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 6v | Diode_SMD:D_SOD-123F | Component family was inferred, but package size was not. |
| J2 | Conn_01x06 | parts:Molex_KK-254_1x06_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| Logo1 | love | parts:love_small | No supported OOMP component family could be inferred. |
| TH1 | Thermistor 10k | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| U5 | MT6701 | Package_SO:SO-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Twisted-Fields/rp2040-motor-controller)


<!-- square:start -->
## Inside the board

[board_pattern_input_encoder](../board_pattern_input_encoder/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Diode](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D1 |
| [Resistor](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R1 |
| [Resistor](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R2 |
| [Resistor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R3 |
| [Header](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J2 |
| [Bypass · +3V3](oomp_normalized/presentation/modules/B7.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) | C6, C5 |
| [Device](oomp_normalized/presentation/modules/B8.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | U5 |
| [Device](oomp_normalized/presentation/modules/B9.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | TH1 |

[Source at d51dc5441a](https://github.com/Twisted-Fields/rp2040-motor-controller/tree/d51dc5441ad7371df24abd6f7f8783ccf11461ff) · [Source manifest](../../config/part_details/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [Twisted-Fields/rp2040-motor-controller](https://github.com/Twisted-Fields/rp2040-motor-controller). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/original/upstream/2-README.md)

Hardware notice · [CERN-OHL-P-2.0](../../config/part_details/oomp_project_github_twisted_fields_rp2040_motor_controller_rp2040_encoder_current/original/upstream/1-LICENSE#L1) · Preserve the project licence document.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including MT6701. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 30 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
