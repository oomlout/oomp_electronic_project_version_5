# Hardware/SparkFun_Tri_Axis_Accel_Breakout-H3LIS331DL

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

OOMP matched **12 of 13 eligible references (92.3%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8, JP9, JP10, JP11 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | H3LIS331DL | LGA-16-3X3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Triple_Axis_Accelerometer_Breakout-H3LIS331DL)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_h3_lis331_dl_spark_fun_tri_axis_accel_breakout_h3_lis331_dl_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0004](../board_pattern_sensor_motion_acceleration/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Tri Axis Accel Breakout H3 LIS331 DL modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0134/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0053/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0114/README.md) |

[Pullups · I²C](#circuit-1) | [Motion sensor](#circuit-2) | [Rail bias](#circuit-3) | [Address bias](#circuit-4) | [Strap](#circuit-5) | [Address](#circuit-6) | [Data only header](#circuit-7) | [I²C header](#circuit-8)

<a name="circuit-1"></a>
### Pullups · I²C · R2 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0125](../functional_block_communication_i2c_pullups/example/example_0125/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_PASTE_NO-SILK (unmatched) |

<a name="circuit-2"></a>
### Motion sensor · U1 · H3LIS331DL

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis331dl](../../navigation/functional_block/sensor/motion/lis331dl/README.md) / [example_0001](../functional_block_sensor_motion_lis331dl/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF · 3.3V to GND<br>↳ Local bypass · C2 0.1uF · 3.3V to GND | U1 H3LIS331DL (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-3"></a>
### Rail bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0979](../functional_block_analog_rail_bias/example/example_0979/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Address bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Address bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0075](../functional_block_configuration_address_bias/example/example_0075/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Strap · JP3 · JUMPER-SMT_2_NC_PASTE_NO-SILK

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0531](../functional_block_configuration_strap/example/example_0531/README.md) | JP3 JUMPER-SMT_2_NC_PASTE_NO-SILK (unmatched) |

<a name="circuit-6"></a>
### Address · JP2 · JUMPER-SMT_2_NO_NO-SILK

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0152](../functional_block_configuration_address/example/example_0152/README.md) | JP2 JUMPER-SMT_2_NO_NO-SILK (unmatched) |

<a name="circuit-7"></a>
### Data only header · J1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Data only header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1516](../functional_block_connector_header/example/example_1516/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J1 CONN_04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### I²C header · J2 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d46a3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1517](../functional_block_connector_header/example/example_1517/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 I2C_STANDARD](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 41 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
