# BEESP12

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_beesp12_beesp12_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_beesp12_beesp12_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | ESP12 | ESP12 | No supported OOMP component family could be inferred. |
| S1 | RESET | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |
| S2 | PROGRAM | TACTILE_SWITCH_SMD_2PIN_TINY | No supported OOMP component family could be inferred. |
| SJ2 | RESET LINK | SJC | No supported OOMP component family could be inferred. |
| XB1 | XBEE-PRO | XBEE-PRO | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/BEESP12)


<!-- square:start -->
## Inside the board

[board_pattern_radio_wifi](../board_pattern_radio_wifi/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Capacitor](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Rail bias](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R1 |
| [Rail bias](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R3 |
| [Rail bias](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R4 |
| [Rail bias](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R5 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R2 |
| [Radio](oomp_normalized/presentation/modules/B7.svg) | [functional_block_communication_radio](../functional_block_communication_radio/README.md) | XB1 |
| [Strap](oomp_normalized/presentation/modules/B8.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) | SJ2 |
| [Switch](oomp_normalized/presentation/modules/B9.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | S2 |
| [Reset](oomp_normalized/presentation/modules/B10.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) | S1 |
| [Device](oomp_normalized/presentation/modules/B11.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | IC1 |

[UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 2ee2f1c564](https://github.com/freetronics/BEESP12/tree/2ee2f1c564e2a73bebf0d4ceccb6df3788e12076) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_beesp12_beesp12_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 6 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [freetronics/BEESP12](https://github.com/freetronics/BEESP12). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.



Hardware notice · [TAPR-OHL](../../config/part_details/oomp_project_github_freetronics_beesp12_beesp12_current/original/working.brd#L179) · Design text. Local review only. Confirm attribution, version, changes and notification terms before distribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP12. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 52 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
