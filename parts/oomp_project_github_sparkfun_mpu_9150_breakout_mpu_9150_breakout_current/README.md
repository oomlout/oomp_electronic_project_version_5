# hardware/mpu-9150_breakout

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

OOMP matched **9 of 10 eligible references (90.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_2_2_nano_farad`](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MPU-9150 | QFN-24-NP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MPU-9150_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mpu_9150_breakout_mpu_9150_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [imu](../../navigation/board_pattern/sensor/motion/imu/README.md) / [nine_axis](../../navigation/board_pattern/sensor/motion/imu/nine_axis/README.md) / [example_0007](../board_pattern_sensor_motion_imu_nine_axis/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="mpu 9150 breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0359/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0159/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0319/README.md) |

[Pullups · I²C](#circuit-1) | [Motion sensor](#circuit-2) | [Capacitor](#circuit-3) | [Address](#circuit-4) | [Strap](#circuit-5) | [I²C header](#circuit-6) | [VCC rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0322](../functional_block_communication_i2c_pullups/example/example_0322/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Motion sensor · U1 · MPU-9150

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [mpu9150](../../navigation/functional_block/sensor/motion/mpu9150/README.md) / [example_0001](../functional_block_sensor_motion_mpu9150/example/example_0001/README.md)<br>↳ Local bypass · C3 10nF · VCC to GND | U1 MPU-9150 (unmatched) · [C3 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |

<a name="circuit-3"></a>
### Capacitor · 0.1uF · 2.2nF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1061](../functional_block_analog_capacitor/example/example_1061/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B4 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1062](../functional_block_analog_capacitor/example/example_1062/README.md) | [C2 2.2nF](https://oom.lt/electronic_capacitor_0402_2_2_nano_farad) |

<a name="circuit-4"></a>
### Address · SJ1 · SOLDERJUMPER_2WAYPASTE2&amp;3

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0184](../functional_block_configuration_address/example/example_0184/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE2&amp;3 (unmatched) |

<a name="circuit-5"></a>
### Strap · 2 × SOLDERJUMPERTRACE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap · SJ2**0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0476](../functional_block_configuration_strap/example/example_0476/README.md) | SJ2**0 SOLDERJUMPERTRACE (unmatched) |
| [B7 · Strap · SJ3**0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0477](../functional_block_configuration_strap/example/example_0477/README.md) | SJ3**0 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-6"></a>
### I²C header · JP1 · 11 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1884](../functional_block_connector_header/example/example_1884/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M11PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

<a name="circuit-7"></a>
### VCC rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1388](../functional_block_power_supply_bypass/example/example_1388/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 47 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
