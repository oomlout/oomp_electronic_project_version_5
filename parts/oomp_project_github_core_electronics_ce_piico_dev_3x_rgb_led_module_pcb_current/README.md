# PiicoDev 3× RGB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_3x_rgb_led_module_pcb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_3x_rgb_led_module_pcb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 15 eligible references (33.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | LED_GlowBit_WS2812B_v5 | CoreElectronics_Components:LED_GlowBit_WS2812B_NoSilk | Component family was inferred, but package size was not. |
| D3 | LED_GlowBit_WS2812B_v5 | CoreElectronics_Components:LED_GlowBit_WS2812B_NoSilk | Component family was inferred, but package size was not. |
| D4 | LED_GlowBit_WS2812B_v5 | CoreElectronics_Components:LED_GlowBit_WS2812B_NoSilk | Component family was inferred, but package size was not. |
| H1 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| H2 | MountingHole | CoreElectronics_Components:MountingHole_2.7mm_M2.5_PadClearance_1.2 | Component family was inferred, but package size was not. |
| J1 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J2 |   | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | PROG | CoreElectronics_Components:PiicoDev_header_programming_test_1x05_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | ADDR | CoreElectronics_Components:SW_DIP_SPSTx02_Slide_DSHP | No supported OOMP component family could be inferred. |
| U1 | ATtiny806-M | Package_DFN_QFN:VQFN-20-1EP_3x3mm_P0.4mm_EP1.7x1.7mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CoreElectronics/CE-PiicoDev-3x-RGB-LED-Module)


<!-- square:start -->
## Inside the board

[board_pattern_lighting_addressable_led](../board_pattern_lighting_addressable_led/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [ATtiny806](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_avr](../functional_block_controller_microcontroller_avr/README.md) | U1, C1 |
| [PiicoDev sockets](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_i2c_piicodev](../functional_block_connector_i2c_piicodev/README.md) | J1, J2 |
| [Programming header](oomp_normalized/presentation/modules/B3.svg) | [functional_block_programming_updi](../functional_block_programming_updi/README.md) | J3 |
| [I2C pull-ups](oomp_normalized/presentation/modules/B4.svg) | [functional_block_communication_i2c_pullups](../functional_block_communication_i2c_pullups/README.md) | JP2, R2, R3 |
| [Address inputs](oomp_normalized/presentation/modules/B5.svg) | [functional_block_configuration_address_switch](../functional_block_configuration_address_switch/README.md) | SW1, JP3, JP5 |
| [Status LED](oomp_normalized/presentation/modules/B6.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D1, R1 |
| [Three RGB pixels](oomp_normalized/presentation/modules/B7.svg) | [functional_block_lighting_addressable_led](../functional_block_lighting_addressable_led/README.md) | D2, D3, D4 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [UPDI](oomp_normalized/presentation/classifications/interface_programming_updi.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 97a609aea5](https://github.com/CoreElectronics/CE-PiicoDev-3x-RGB-LED-Module/tree/97a609aea59085be8d46efdda8cc02d590375b66) · [Source manifest](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_3x_rgb_led_module_pcb_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 8 footprints remain unmatched.

Original design from [CoreElectronics/CE-PiicoDev-3x-RGB-LED-Module](https://github.com/CoreElectronics/CE-PiicoDev-3x-RGB-LED-Module). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_3x_rgb_led_module_pcb_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_3x_rgb_led_module_pcb_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The ATtiny accepts I2C commands and connects to the first of three cascaded pixels.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check switch settings, pixel order and upstream LED variant. Firmware behaviour has not been tested. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
