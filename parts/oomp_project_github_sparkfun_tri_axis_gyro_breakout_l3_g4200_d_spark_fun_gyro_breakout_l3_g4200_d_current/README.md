# Hardware/SparkFun_Gyro_Breakout-L3G4200D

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

OOMP matched **10 of 11 eligible references (90.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | L3G4200D | LGA16-4X4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Tri-Axis_Gyro_Breakout-L3G4200D)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [angular_velocity](../../navigation/board_pattern/sensor/motion/angular_velocity/README.md) / [example_0004](../board_pattern_sensor_motion_angular_velocity/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Gyro Breakout L3 G4200 D modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0930/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0142/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0437/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0835/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Motion sensor](#circuit-2) | [Capacitor](#circuit-3) | [Resistor](#circuit-4) | [Address](#circuit-5) | [Mode](#circuit-6) | [I²C header](#circuit-7)

<a name="circuit-1"></a>
### Pullups · I²C · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0322](../functional_block_communication_i2c_pullups/example/example_0322/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Motion sensor · U1 · L3G4200D

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [l3g4200d](../../navigation/functional_block/sensor/motion/l3g4200d/README.md) / [example_0001](../functional_block_sensor_motion_l3g4200d/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND (inferred, 2.18 mm)<br>↳ Local bypass · C2 10uF · VCC to GND | U1 L3G4200D (unmatched) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B9 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 10nF · 470nF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1710](../functional_block_analog_capacitor/example/example_1710/README.md) | [C3 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B4 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1711](../functional_block_analog_capacitor/example/example_1711/README.md) | [C4 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) |

<a name="circuit-4"></a>
### Resistor · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1294](../functional_block_analog_resistor/example/example_1294/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-5"></a>
### Address · SJ1 · I2C-Add

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0258](../functional_block_configuration_address/example/example_0258/README.md) | SJ1 I2C-Add (unmatched) |

<a name="circuit-6"></a>
### Mode · SJ2 · I2C-Mode

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0062](../functional_block_configuration_mode/example/example_0062/README.md) | SJ2 I2C-Mode (unmatched) |

<a name="circuit-7"></a>
### I²C header · JP1 · 8 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2847](../functional_block_connector_header/example/example_2847/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 OUTPUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 43 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
