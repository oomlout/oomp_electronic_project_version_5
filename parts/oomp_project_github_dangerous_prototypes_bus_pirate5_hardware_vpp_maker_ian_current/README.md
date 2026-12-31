# VPP Maker 1 REV6

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_vpp_maker_ian_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_vpp_maker_ian_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 23 eligible references (47.8%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C13 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R23 | 1 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R24 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R25, R27, R29 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R28 | 1 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C14 | 10uF/16V/CASE-A | Capacitor_Tantalum_SMD:CP_EIA-3216-18_Kemet-A | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 47uF/25V/CASE-D | Capacitor_Tantalum_SMD:CP_EIA-7343-31_Kemet-D | Component family was inferred, but package size was not. |
| D2 | BAT54W | Package_TO_SOT_SMD:SOT-23 | BAT54W SOD-323 has two terminals. The PCB footprint indicates a different package. |
| D3 | BZT52C18W (18V) | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D4 | BZT52C4V7W (4.7V) | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| J1 | Conn_01x10 | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| L1 | 680uH | Library:L_YP0504 | Component family was inferred, but package size was not. |
| Q1 | MMBT3906 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBT3904 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | MMBT3904 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | MMBT3904 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R22 | 9K1 | Resistor_SMD:R_0805_2012Metric | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/BusPirate5-hardware)


<!-- square:start -->
## Inside the board

[board_pattern_power_converter_boost](../board_pattern_power_converter_boost/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Host interface](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_header_gpio](../functional_block_connector_header_gpio/README.md) | J1, J2 |
| [Input indicator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_indicator_status_power](../functional_block_indicator_status_power/README.md) | D1, R1 |
| [VPP boost](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_switching_converter_boost](../functional_block_power_supply_switching_converter_boost/README.md) | Q4, L1, D2, D3, C13, C14, C15 |
| [VPP feedback](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_voltage_divider](../functional_block_analog_voltage_divider/README.md) | R22, R24, D4 |
| [VPP output control](oomp_normalized/presentation/modules/B5.svg) | [functional_block_power_supply_load_switch](../functional_block_power_supply_load_switch/README.md) | Q1, Q2, Q3, R23, R25, R27, R28, R29 |
| [Target header](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_header_gpio](../functional_block_connector_header_gpio/README.md) | J4 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Bus Pirate 10-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_bus_pirate.svg)

[Source at acb9cd667c](https://github.com/DangerousPrototypes/BusPirate5-hardware/tree/acb9cd667ce608e7eb560a663938787343b424c4) · [Source manifest](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_vpp_maker_ian_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 12 footprints remain unmatched.

Original design from [DangerousPrototypes/BusPirate5-hardware](https://github.com/DangerousPrototypes/BusPirate5-hardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.TXT](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_vpp_maker_ian_current/original/upstream/1-LICENSE.TXT)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The host supplies PWM to a discrete boost circuit. The board exposes both VPP and a separately switched VPP output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 73 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check connector orientation, voltage levels and fitted options before reuse.
<!-- catalogue-blocks:end -->
