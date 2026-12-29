# Hardware/AK9753 Human Movement Sensor

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **14 of 15 eligible references (93.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | AK9753 | SON10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Human_Presence_Sensor_Breakout_AK9753)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_human_presence_sensor_breakout_ak9753_ak9753_human_movement_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [infrared](../../navigation/board_pattern/sensor/optical/infrared/README.md) / [presence](../../navigation/board_pattern/sensor/optical/infrared/presence/README.md) / [example_0002](../board_pattern_sensor_optical_infrared_presence/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="AK9753 Human Movement Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0977/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0234/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0154/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0456/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0876/README.md) |

**Still to verify** · AK9753 value uses AK9750 symbol.

[Qwiic · I²C](#circuit-1) | [Pullups · I²C](#circuit-2) | [Optical sensor](#circuit-3) | [Address bias](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Strap](#circuit-7) | [Address](#circuit-8) | [Data only header](#circuit-9)

<a name="circuit-1"></a>
### Qwiic · I²C · J2 · QWIIC_CONNECTORJS-1MM

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Qwiic · I²C · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0192](../functional_block_connector_i2c_qwiic/example/example_0192/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-2"></a>
### Pullups · I²C · R4 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0335](../functional_block_communication_i2c_pullups/example/example_0335/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP7 JUMPER-SMT_3_2-NC_PASTE_SILK (unmatched) |

<a name="circuit-3"></a>
### Optical sensor · U2 · AK9753

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [ak9753](../../navigation/functional_block/sensor/optical/ak9753/README.md) / [example_0001](../functional_block_sensor_optical_ak9753/example/example_0001/README.md)<br>↳ Local bypass · C1 1.0uF · 3.3V to GND<br>↳ Local bypass · C4 1.0uF · VDD to GND | U2 AK9753 (unmatched) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Address bias · 2 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0103](../functional_block_configuration_address_bias/example/example_0103/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Address bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0104](../functional_block_configuration_address_bias/example/example_0104/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Rail bias · R6 · 330

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2084](../functional_block_analog_rail_bias/example/example_2084/README.md) | [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-6"></a>
### Resistor · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1337](../functional_block_analog_resistor/example/example_1337/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Strap · JP8 · JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1116](../functional_block_configuration_strap/example/example_1116/README.md) | JP8 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-8"></a>
### Address · 2 × JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Address · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0269](../functional_block_configuration_address/example/example_0269/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B10 · Address · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0268](../functional_block_configuration_address/example/example_0268/README.md) | JP5 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-9"></a>
### Data only header · J5 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dc2d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2931](../functional_block_connector_header/example/example_2931/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J5 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 48 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

AK9753 value uses AK9750 symbol.
<!-- catalogue-blocks:end -->
