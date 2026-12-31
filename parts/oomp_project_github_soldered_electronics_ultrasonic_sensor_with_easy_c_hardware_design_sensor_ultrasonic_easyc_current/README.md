# CAD/V1.1.1/Ultrasonic sensor with easyC

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **18 of 18 eligible references (100.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 35 footprints. The last render placed 10 component models. Check model coverage for —, —, K5, K2, K4, —, —, —, —, —, L1, —. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| K1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K2, K4 | 2 | [`electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf`](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| K3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| K5 | 1 | [`electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s`](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| L1 | 1 | [`electronic_inductor_0806_2_2_micro_henry`](https://oom.lt/electronic_inductor_0806_2_2_micro_henry) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr`](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a`](https://oom.lt/electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/SolderedElectronics/Ultrasonic-sensor-with-easyC-hardware-design)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_ultrasonic_sensor_with_easy_c_hardware_design_sensor_ultrasonic_easyc_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [ultrasonic](../../navigation/board_pattern/sensor/ultrasonic/README.md) / [example_0001](../board_pattern_sensor_ultrasonic/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Ultrasonic Sensor easyC modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0012/README.md) · [UPDI](../interface_programming_updi/example/example_0001/README.md) |
| [Connector standard](../connector_standard/README.md) | [easyC](../connector_standard_i2c_easyc/example/example_0001/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0006/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0008/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0011/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0013/README.md) |

[Switching converter](#circuit-1) | [Easyc · I²C](#circuit-2) | [Pullups · I²C](#circuit-3) | [Microcontroller](#circuit-4) | [Address](#circuit-5) | [Power and data header](#circuit-6) | [Updi](#circuit-7)

<a name="circuit-1"></a>
### Switching converter · U2 · TPS613222A

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps613222a](../../navigation/functional_block/power_supply/switching_converter/boost/tps613222a/README.md) / [example_0002](../functional_block_power_supply_switching_converter_boost_tps613222a/example/example_0002/README.md)<br>↳ Output bypass · C2 CL10A226MPCNUBE · 5V to GND<br>↳ Output bypass · C3 CL10A226MPCNUBE · 5V to GND | [U2 TPS613222A](https://oom.lt/electronic_ic_power_management_boost_converter_sot_23_5_texas_instruments_tps613222a) · [L1 DFE201612E-2R2M=P2](https://oom.lt/electronic_inductor_0806_2_2_micro_henry) · [C4 C1608X7S1A475K080AC](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C2 CL10A226MPCNUBE](https://oom.lt/electronic_capacitor_0603_22_micro_farad) · [C3 CL10A226MPCNUBE](https://oom.lt/electronic_capacitor_0603_22_micro_farad) |

<a name="circuit-2"></a>
### Easyc · I²C · K2 · easyC-SMD

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Easyc · I²C · K2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [easyc](../../navigation/functional_block/connector/i2c/easyc/README.md) / [example_0006](../functional_block_connector_i2c_easyc/example/example_0006/README.md) | [K2 easyC-SMD](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) · [K4 easyC-SMD](https://oom.lt/electronic_connector_easyc_1_25_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_gh_tf) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0093](../functional_block_communication_i2c_pullups/example/example_0093/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Microcontroller · U1 · ATTINY404-SSNR

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [attiny404](../../navigation/functional_block/controller/microcontroller/avr/attiny404/README.md) / [example_0001](../functional_block_controller_microcontroller_avr_attiny404/example/example_0001/README.md)<br>↳ Local bypass · C1 100n · 3V3 to GND | [U1 ATTINY404-SSNR](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_soic_14_microchip_attiny404_ssnr) · [C1 100n](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Address · K5 · DSHP03TS-S

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · K5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [switch](../../navigation/functional_block/configuration/address/switch/README.md) / [example_0001](../functional_block_configuration_address_switch/example/example_0001/README.md) | [K5 DSHP03TS-S](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_dshp03ts_s) |

<a name="circuit-6"></a>
### Power and data header · K1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · K1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1294](../functional_block_connector_header/example/example_1294/README.md)<br>K1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [K1 HEADER_MALE_4X1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-7"></a>
### Updi · K3 · HEADER-UPDI

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Updi · K3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03080f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [updi](../../navigation/functional_block/programming/updi/README.md) / [example_0003](../functional_block_programming_updi/example/example_0003/README.md)<br>K3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [updi](../../navigation/functional_block/connector/updi/README.md) / [header](../../navigation/functional_block/connector/updi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/updi/header/2_54_mm/README.md) | [K3 HEADER-UPDI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

K1 carries 5V, ground, ECHO and TRIG directly to the external sensor interface. The 3V3 MCU has no level translator on these two lines. K2/K4 expose I2C and K3 takes UPDI. Signal tolerance is unverified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B6) | Ultrasonic sensor | TRIG and ECHO reach PA5 and PA4. The header provides 5V and ground. Signal compatibility is unverified. |
| [K3](oomp_normalized/presentation/functional_blocks.html#B7) | UPDI programming | Exposes 3V3, GND, UPDI · connects to U1 ATTINY404-SSNR |
<!-- catalogue-blocks:end -->
