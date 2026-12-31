# Arduino_Nano

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tofergregg_ibm_wheelwriter_hack_arduino_nano_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tofergregg_ibm_wheelwriter_hack_arduino_nano_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 9 eligible references (11.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 9 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_1206_200_ohm`](https://oom.lt/electronic_resistor_1206_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| P1 | Digital | Socket_Arduino_Nano:Socket_Strip_Arduino_1x15 | No supported OOMP component family could be inferred. |
| P2 | Analog | Socket_Arduino_Nano:Socket_Strip_Arduino_1x15 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P4 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P5 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| P6 | CONN_01X01 | Socket_Arduino_Nano:1pin_Nano | No supported OOMP component family could be inferred. |
| Q1 | 2N7002 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | Typewriter | JST_Connector:ph-connectorJST1x3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tofergregg/IBM-Wheelwriter-Hack)


<!-- square:start -->
## Inside the board

[board_pattern_adapter_carrier](../board_pattern_adapter_carrier/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Nano sockets](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | P1, P2 |
| [Typewriter interface](oomp_normalized/presentation/modules/B2.svg) | [functional_block_interface_typewriter](../functional_block_interface_typewriter/README.md) | U1, Q1, R1 |
| [Separate pads](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | P3, P4, P5, P6 |

**Legacy conversion notes**

- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 04584c7f34](https://github.com/tofergregg/IBM-Wheelwriter-Hack/tree/04584c7f348c8331dafaf8f94d2656ac42dfc9a9) · [Source manifest](../../config/part_details/oomp_project_github_tofergregg_ibm_wheelwriter_hack_arduino_nano_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 1 placements, 0 missing models and 0 placements to review. 8 footprints remain unmatched.

Original design from [tofergregg/IBM-Wheelwriter-Hack](https://github.com/tofergregg/IBM-Wheelwriter-Hack). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_tofergregg_ibm_wheelwriter_hack_arduino_nano_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_tofergregg_ibm_wheelwriter_hack_arduino_nano_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Nano headers drive a typewriter interface through a discrete MOSFET stage.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 42 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the circuit on pins 2 and 3. The four isolated contacts do not show a shared data path. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
