# Hardware/LSM6DS3_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 15 eligible references (86.7%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 25 footprints. The last render placed 7 component models. Check model coverage for U2, L1, JP2, JP11, SJ1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP11 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | RES-07859 | 0603 | No supported OOMP component family could be inferred. |
| U2 | LSM6DS3 | LGA14L_DOT_INDICATOR | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LSM6DS3_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [imu](../../navigation/board_pattern/sensor/motion/imu/README.md) / [six_axis](../../navigation/board_pattern/sensor/motion/imu/six_axis/README.md) / [example_0010](../board_pattern_sensor_motion_imu_six_axis/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="LSM6 DS3 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0431/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0059/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0196/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0390/README.md) |

[Pullups · I²C](#circuit-1) | [Motion sensor](#circuit-2) | [Rail bias](#circuit-3) | [Strap](#circuit-4) | [Address](#circuit-5) | [Power header](#circuit-6) | [Return only header](#circuit-7) | [I²C header](#circuit-8) | [Inductor](#circuit-9)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0205](../functional_block_communication_i2c_pullups/example/example_0205/README.md) | [R1 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ2 S_MODE (unmatched) |

<a name="circuit-2"></a>
### Motion sensor · U2 · LSM6DS3

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm6ds3](../../navigation/functional_block/sensor/motion/lsm6ds3/README.md) / [example_0003](../functional_block_sensor_motion_lsm6ds3/example/example_0003/README.md)<br>↳ Local bypass · C3 0.1uF · VDD to GND<br>↳ Local bypass · C4 0.1uF · 3.3V to GND | U2 LSM6DS3 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Rail bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1394](../functional_block_analog_rail_bias/example/example_1394/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Strap · 2 × JUMPER-PAD-2-NC_BY_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0726](../functional_block_configuration_strap/example/example_0726/README.md) | SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B5 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0727](../functional_block_configuration_strap/example/example_0727/README.md) | SJ4 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |

<a name="circuit-5"></a>
### Address · SJ1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0193](../functional_block_configuration_address/example/example_0193/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

<a name="circuit-6"></a>
### Power header · JP2 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2033](../functional_block_connector_header/example/example_2033/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP2 3.3V](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-7"></a>
### Return only header · JP11 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Return only header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2035](../functional_block_connector_header/example/example_2035/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [JP11 GND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### I²C header · 6 pads · 2.54 mm · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2036](../functional_block_connector_header/example/example_2036/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B10 · I²C header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2034](../functional_block_connector_header/example/example_2034/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP3 IO](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-9"></a>
### Inductor · L1 · RES-07859

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Inductor · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [inductor](../../navigation/functional_block/power_supply/inductor/README.md) / [example_0059](../functional_block_power_supply_inductor/example/example_0059/README.md) | L1 RES-07859 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 49 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
