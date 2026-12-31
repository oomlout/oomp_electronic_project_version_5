# GPSModule

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_gpsmodule_gpsmodule_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_freetronics_gpsmodule_gpsmodule_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 16 eligible references (68.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_0_ohm`](https://oom.lt/electronic_resistor_0603_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | CR1632 3V | BATCON_16MM | No supported OOMP component family could be inferred. |
| IC1 | MCP1700T-3302E | SOT23 | No supported OOMP component family could be inferred. |
| IC2 | FGPMMOPA6H | GPS | No supported OOMP component family could be inferred. |
| J1 | U.FL-R-SMT-1(10) | UFL | No supported OOMP component family could be inferred. |
| L1 | 600R at 100MHz | 0603 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/freetronics/GPSModule)


<!-- square:start -->
## Inside the board

[board_pattern_gnss](../board_pattern_gnss/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | LED2, R2 |
| [Indicator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_indicator_status_power](../functional_block_indicator_status_power/README.md) | LED1, R1 |
| [MCP1700T-3302E](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_linear_regulator_mcp1700](../functional_block_power_supply_linear_regulator_mcp1700/README.md) | IC1 |
| [Capacitors · +3V3](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C3, C2 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C4 |
| [Resistor](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R3 |
| [Resistor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) | R4 |
| [Contact](oomp_normalized/presentation/modules/B9.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J2 |
| [Inductor](oomp_normalized/presentation/modules/B11.svg) | [functional_block_power_supply_inductor](../functional_block_power_supply_inductor/README.md) | L1 |
| [Device](oomp_normalized/presentation/modules/B12.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | B1 |
| [Device](oomp_normalized/presentation/modules/B13.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | IC2 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 4892f6bf78](https://github.com/freetronics/GPSModule/tree/4892f6bf7833b517c6e16fc8ce666c80d0e2a7d3) · [Source manifest](../../config/part_details/oomp_project_github_freetronics_gpsmodule_gpsmodule_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [freetronics/GPSModule](https://github.com/freetronics/GPSModule). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.markdown](../../config/part_details/oomp_project_github_freetronics_gpsmodule_gpsmodule_current/original/upstream/1-README.markdown)

Hardware notice · [TAPR-OHL](../../config/part_details/oomp_project_github_freetronics_gpsmodule_gpsmodule_current/original/working.brd#L242) · Design text. Local review only. Confirm attribution, version, changes and notification terms before distribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including FGPMMOPA6H. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
