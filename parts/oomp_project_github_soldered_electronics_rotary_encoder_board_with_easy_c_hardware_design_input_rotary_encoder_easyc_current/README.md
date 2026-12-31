# CAD/V1.1.0/Rotary encoder with easyC

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_rotary_encoder_board_with_easy_c_hardware_design_input_rotary_encoder_easyc_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

OOMP matched **21 of 22 eligible references (95.5%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 38 footprints. The last render placed 14 component models. Check model coverage for K3, K4, K1, U1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1, K3 | 2 | [`electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf`](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| K2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K4 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R2 | 2 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr`](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | ROTARY_ENCODER | e-radionica.com footprinti:ROTARY_ENCODER | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/Rotary-encoder-board-with-easyC-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_rotary_encoder_board_with_easy_c_hardware_design_input_rotary_encoder_easyc_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [encoder](../../navigation/board_pattern/input/encoder/README.md) / [example_0001](../board_pattern_input_encoder/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Rotary Encoder easyC modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0089/README.md) · [UPDI](../interface_programming_updi/example/example_0009/README.md) |
| [Connector standard](../connector_standard/README.md) | [easyC](../connector_standard_i2c_easyc/example/example_0007/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0038/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0072/README.md) |

[Rotary encoder](#circuit-1) | [Easyc · I²C](#circuit-2) | [Pullups · I²C](#circuit-3) | [Microcontroller](#circuit-4) | [Address](#circuit-5) | [Updi](#circuit-6)

<a name="circuit-1"></a>
### Rotary encoder · U1 · ROTARY_ENCODER

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Rotary encoder · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [rotary_encoder](../../navigation/functional_block/input/rotary_encoder/README.md) / [example_0010](../functional_block_input_rotary_encoder/example/example_0010/README.md) | U1 ROTARY_ENCODER (unmatched) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R1 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C1 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R2 470](https://oom.lt/electronic_resistor_0603_470_ohm) · [C2 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C3 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Easyc · I²C · K1 · easyC-SMD

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Easyc · I²C · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [easyc](../../navigation/functional_block/connector/i2c/easyc/README.md) / [example_0001](../functional_block_connector_i2c_easyc/example/example_0001/README.md) | [K1 easyC-SMD](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) · [K3 easyC-SMD](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) |

<a name="circuit-3"></a>
### Pullups · I²C · R7 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0086](../functional_block_communication_i2c_pullups/example/example_0086/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U2 · ATTINY404-SSNR

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [attiny404](../../navigation/functional_block/controller/microcontroller/avr/attiny404/README.md) / [example_0003](../functional_block_controller_microcontroller_avr_attiny404/example/example_0003/README.md)<br>↳ Local bypass · C4 100n · 3V3 to GND | [U2 ATTINY404-SSNR](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr) · [C4 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Address · K4 · DSHP03TS-S

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · K4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [switch](../../navigation/functional_block/configuration/address/switch/README.md) / [example_0001](../functional_block_configuration_address_switch/example/example_0001/README.md) | [K4 DSHP03TS-S](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s) |

<a name="circuit-6"></a>
### Updi · K2 · HEADER-UPDI

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Updi · K2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=13f1cb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [updi](../../navigation/functional_block/programming/updi/README.md) / [example_0003](../functional_block_programming_updi/example/example_0003/README.md)<br>K2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [updi](../../navigation/functional_block/connector/updi/README.md) / [header](../../navigation/functional_block/connector/updi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/updi/header/2_54_mm/README.md) | [K2 HEADER-UPDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

K1 and K3 take I2C and K2 takes UPDI. K4 returns ADD1 through ADD3 to ground independently. A, B and switch each have pull-up, series and shunt elements.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 63 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K2](oomp_normalized/presentation/functional_blocks.html#B6) | UPDI programming | Exposes 3V3, GND, UPDI · connects to U2 ATTINY404-SSNR |
<!-- catalogue-blocks:end -->
