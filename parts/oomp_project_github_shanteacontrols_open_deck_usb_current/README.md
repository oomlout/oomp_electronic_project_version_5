# USB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_shanteacontrols_open_deck_usb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_shanteacontrols_open_deck_usb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 8 eligible references (62.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x`](https://oom.lt/electronic_diode_tvs_array_sot_143_nxp_prtr5v0u2x) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CONN2 | Conn_01x04 | Igor:CONN_SM04B-SRSS-TB_JST | Component family was inferred, but package size was not. |
| FB1 | FerriteBead | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | USB_C_Receptacle_USB2.0_16P | Connector_USB:USB_C_Receptacle_G-Switch_GT-USB-7051x | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/shanteacontrols/OpenDeck)


<!-- square:start -->
## Inside the board

[board_pattern_adapter_usb](../board_pattern_adapter_usb/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [USB-C receptacle](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_usb_type_c](../functional_block_connector_usb_type_c/README.md) | J1, R1, R2, FB1 |
| [USB protection](oomp_normalized/presentation/modules/B2.svg) | [functional_block_protection_usb](../functional_block_protection_usb/README.md) | D1 |
| [USB breakout](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | CONN2 |
| [Grounded mounts](oomp_normalized/presentation/modules/B4.svg) | [functional_block_mechanical_mounting](../functional_block_mechanical_mounting/README.md) | H1, H2 |

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 4708651d53](https://github.com/shanteacontrols/OpenDeck/tree/4708651d53f77460529ac940f876c2de02a58dc1) · [Source manifest](../../config/part_details/oomp_project_github_shanteacontrols_open_deck_usb_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 3 placements, 0 missing models and 0 placements to review. 3 footprints remain unmatched.

Original design from [shanteacontrols/OpenDeck](https://github.com/shanteacontrols/OpenDeck). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_shanteacontrols_open_deck_usb_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_shanteacontrols_open_deck_usb_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The adapter provides a protected USB 2 connection on a four-pin header.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 35 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the breakout pin order. The CC resistors do not imply USB power negotiation.
<!-- catalogue-blocks:end -->
