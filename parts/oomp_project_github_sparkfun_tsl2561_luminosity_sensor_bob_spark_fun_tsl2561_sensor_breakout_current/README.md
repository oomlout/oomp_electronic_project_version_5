# Hardware/SparkFun_TSL2561_Sensor_Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tsl2561_luminosity_sensor_bob_spark_fun_tsl2561_sensor_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 17 footprints. The last render placed 6 component models. Check model coverage for SJ1, U1, SJ2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SJ1 | JUMPER-PAD-3-NC_BY_PASTE | PAD-JUMPER-3-NC_BY_PASTE_YES_SILK_FULL_BOX | No supported OOMP component family could be inferred. |
| SJ2 | SOLDERJUMPER_2WAYS | SJ_3 | No supported OOMP component family could be inferred. |
| U1 | TSL2561FN | FN-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TSL2561_Luminosity_Sensor_BOB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_tsl2561_luminosity_sensor_bob_spark_fun_tsl2561_sensor_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [example_0035](../board_pattern_sensor_breakout_i2c/example/example_0035/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun TSL2561 Sensor Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0119/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0047/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0100/README.md) |

[Pullups · I²C](#circuit-1) | [Optical sensor](#circuit-2) | [Rail bias](#circuit-3) | [Address](#circuit-4) | [I²C header](#circuit-5)

<a name="circuit-1"></a>
### Pullups · I²C · R2 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0121](../functional_block_communication_i2c_pullups/example/example_0121/README.md) | [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |

<a name="circuit-2"></a>
### Optical sensor · U1 · TSL2561FN

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Optical sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [tsl2561](../../navigation/functional_block/sensor/optical/tsl2561/README.md) / [example_0005](../functional_block_sensor_optical_tsl2561/example/example_0005/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND | U1 TSL2561FN (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0956](../functional_block_analog_rail_bias/example/example_0956/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0957](../functional_block_analog_rail_bias/example/example_0957/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Address · SJ2 · SOLDERJUMPER_2WAYS

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0150](../functional_block_configuration_address/example/example_0150/README.md) | SJ2 SOLDERJUMPER_2WAYS (unmatched) |

<a name="circuit-5"></a>
### I²C header · JP1 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=19b5cc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1509](../functional_block_connector_header/example/example_1509/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 27 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
