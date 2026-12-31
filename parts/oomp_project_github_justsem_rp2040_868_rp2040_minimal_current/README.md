# RP2040_minimal

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_justsem_rp2040_868_rp2040_minimal_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_justsem_rp2040_868_rp2040_minimal_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 33 eligible references (69.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C17 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_27_pico_farad`](https://oom.lt/electronic_capacitor_0402_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6, C7, C9, C11, C12, C13, C14, C15, C16 | 10 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C10 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| H4 | MountingHole | MountingHole:MountingHole_2.7mm_M2.5 | Component family was inferred, but package size was not. |
| J1 | USB_B_Micro | RP2040_minimal:USB_Micro-B_Amphenol_10103594-0001LF_Horizontal_modified | No supported OOMP component family could be inferred. |
| J3 | Conn_02x18_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x18_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | Conn_02x18_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x18_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| U1 | NCP1117-3.3_SOT223 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U2 | W25Q128JVS | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| Y1 | ABLS-12.000MHZ-B4-T | RP2040_minimal:Crystal_SMD_HC49-US | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/justsem/RP2040-868)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_rp2040](../board_pattern_mcu_rp2040/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [RP2040 core](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_rp2040](../functional_block_controller_rp2040/README.md) | U3, C5, C6, C7, C8, C9, C10, C11, C12, C13, C14, C15, C16 |
| [QSPI boot flash](oomp_normalized/presentation/modules/B2.svg) | [functional_block_memory_flash](../functional_block_memory_flash/README.md) | U2, J2, R1, R2, C17 |
| [12 MHz crystal](oomp_normalized/presentation/modules/B3.svg) | [functional_block_clock_crystal](../functional_block_clock_crystal/README.md) | Y1, R5, C2, C3 |
| [Micro USB](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_usb_micro](../functional_block_connector_usb_micro/README.md) | J1, R3, R4 |
| [NCP1117 regulator](oomp_normalized/presentation/modules/B5.svg) | [functional_block_power_supply_regulator](../functional_block_power_supply_regulator/README.md) | U1, C1, C4 |
| [GPIO and debug headers](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_gpio_header](../functional_block_connector_gpio_header/README.md) | J3, J4 |

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.

[Source at f991cf9d8a](https://github.com/justsem/RP2040-868/tree/f991cf9d8a81f4dbb168c7d7c67addba6eb69387) · [Source manifest](../../config/part_details/oomp_project_github_justsem_rp2040_868_rp2040_minimal_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 23 placements, 0 missing models and 0 placements to review. 6 footprints remain unmatched.

Original design from [justsem/RP2040-868](https://github.com/justsem/RP2040-868). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_justsem_rp2040_868_rp2040_minimal_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_justsem_rp2040_868_rp2040_minimal_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An RP2040 with QSPI flash and a crystal exposes GPIO, analogue inputs and debugging on two pin banks.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 194 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check header orientation and the flash-select strap before use. R2 is marked DNF. KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
<!-- catalogue-blocks:end -->
