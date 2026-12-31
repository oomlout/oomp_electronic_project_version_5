# usb_c_power

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alvarop_usb_c_power_usb_c_power_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alvarop_usb_c_power_usb_c_power_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 23 eligible references (65.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6 | 3 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R8 | 3 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0805_5100_ohm`](https://oom.lt/electronic_resistor_0805_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0402_49900_ohm`](https://oom.lt/electronic_resistor_0402_49900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 3.3uF | Capacitor_SMD:C_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| C7 | 390pF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 390pF | Capacitor_SMD:C_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| D2 | BZT52C10LP-7 | Diode_SMD:D_0402_1005Metric | The exact normalized component is not present in the OOMP parts directory. |
| J1 | USB_C_Receptacle | alvarop:MOLEX-1054500101 | Component family was inferred, but package size was not. |
| J2 | ‎282837-2‎ | alvarop:‎282837-2‎ | Component family was inferred, but package size was not. |
| Q1 | IRF9358TRPBF | Package_SO:SO-8_3.9x4.9mm_P1.27mm | Component family was inferred, but package size was not. |
| U1 | CYPD3177 | Package_DFN_QFN:QFN-24-1EP_4x4mm_P0.5mm_EP2.8x2.8mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alvarop/usb_c_power)


<!-- square:start -->
## Inside the board

[board_pattern_power_converter_usb_pd](../board_pattern_power_converter_usb_pd/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [CYPD3177 sink controller](oomp_normalized/presentation/modules/B1.svg) | [functional_block_communication_usb_power_delivery](../functional_block_communication_usb_power_delivery/README.md) | U1, C1, C2, C3, C4, R1, R2, R3, R4, R5, R6, R7, R8 |
| [USB-C power input](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_usb_type_c](../functional_block_connector_usb_type_c/README.md) | J1, C5, C7, C8 |
| [DC output switch](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_load_switch](../functional_block_power_supply_load_switch/README.md) | Q1, R9, R12, R13, D2, C6 |
| [Output terminal](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_terminal](../functional_block_connector_terminal/README.md) | J2 |
| [Controller LED](oomp_normalized/presentation/modules/B5.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D1, R10 |

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 1cfc0e7961](https://github.com/alvarop/usb_c_power/tree/1cfc0e7961c2fcb53f0b5a8183ec999609418b8a) · [Source manifest](../../config/part_details/oomp_project_github_alvarop_usb_c_power_usb_c_power_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 15 placements, 0 missing models and 0 placements to review. 8 footprints remain unmatched.

Original design from [alvarop/usb_c_power](https://github.com/alvarop/usb_c_power). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alvarop_usb_c_power_usb_c_power_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alvarop_usb_c_power_usb_c_power_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The CYPD3177 controls the switch feeding the two-contact output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 104 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The recorded DNP positions select operating options. Confirm the actual population before use. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
