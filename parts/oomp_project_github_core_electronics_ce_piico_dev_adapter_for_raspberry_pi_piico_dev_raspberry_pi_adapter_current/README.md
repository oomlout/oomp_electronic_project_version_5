# PiicoDev Raspberry Pi adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 10 eligible references (50.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_18_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_18_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_120_ohm`](https://oom.lt/electronic_resistor_0402_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Raspberry_Pi_2_3 | CoreElectronics_Components:PinSocket_2x20_P2.54mm_Vertical_SMD_With_Post | PCB pad count or mounting type conflicts with the inferred part. |
| J2 | Conn_PiicoDev_socket | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | Conn_PiicoDev_socket | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | Conn_PiicoDev_socket | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | Conn_PiicoDev_socket | Connector_JST:JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CoreElectronics/CE-PiicoDev-Adapter-for-Raspberry-Pi)


<!-- square:start -->
## Inside the board

[board_pattern_adapter_i2c](../board_pattern_adapter_i2c/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Raspberry Pi header](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_header_gpio](../functional_block_connector_header_gpio/README.md) | J1 |
| [Four PiicoDev ports](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_i2c_piicodev](../functional_block_connector_i2c_piicodev/README.md) | J2, J3, J4, J5 |
| [Prototyping header](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_header_gpio](../functional_block_connector_header_gpio/README.md) | J6 |
| [I2C pull-ups](oomp_normalized/presentation/modules/B4.svg) | [functional_block_communication_i2c_pullups](../functional_block_communication_i2c_pullups/README.md) | JP1, R1, R2 |
| [Series resistors](oomp_normalized/presentation/modules/B5.svg) | [functional_block_communication_i2c_series](../functional_block_communication_i2c_series/README.md) | R3, R4 |

[Raspberry Pi 40-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_raspberry_pi_40_pin.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 46dac225de](https://github.com/CoreElectronics/CE-PiicoDev-Adapter-for-Raspberry-Pi/tree/46dac225de1ddcb074ff6a4a7dc9bc8e792e821d) · [Source manifest](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [CoreElectronics/CE-PiicoDev-Adapter-for-Raspberry-Pi](https://github.com/CoreElectronics/CE-PiicoDev-Adapter-for-Raspberry-Pi). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_core_electronics_ce_piico_dev_adapter_for_raspberry_pi_piico_dev_raspberry_pi_adapter_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The four I2C ports share a pair of series resistors with a selectable pull-up network.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 85 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify pin 1 orientation and the total pull-up load across the connected boards. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
