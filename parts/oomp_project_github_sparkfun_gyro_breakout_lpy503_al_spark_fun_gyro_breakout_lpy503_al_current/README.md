# Hardware/SparkFun_Gyro_Breakout-LPY503AL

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

OOMP matched **16 of 17 eligible references (94.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C7, C8 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_33000_ohm`](https://oom.lt/electronic_resistor_0402_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R10 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | LPY5XXX | ST-GYRO | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Gyro_Breakout-LPY503AL)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [angular_velocity](../../navigation/board_pattern/sensor/motion/angular_velocity/README.md) / [example_0002](../board_pattern_sensor_motion_angular_velocity/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Gyro Breakout LPY503 AL modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0245/README.md) |

[RC filter](#circuit-1) | [Motion sensor](#circuit-2) | [Pulldown](#circuit-3) | [Power and data header](#circuit-4) | [Data only header](#circuit-5)

<a name="circuit-1"></a>
### RC filter · 2 × 0 ohm · 470nF

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RC filter · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0007](../functional_block_analog_rc_filter/example/example_0007/README.md) | [C5 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C6 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B2 · RC filter · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0008](../functional_block_analog_rc_filter/example/example_0008/README.md) | [R9 0 ohm](https://oom.lt/electronic_resistor_0402_0_ohm) · R5 DNP (unmatched) · [R6 33K](https://oom.lt/electronic_resistor_0402_33000_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B3 · RC filter · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [example_0009](../functional_block_analog_rc_filter/example/example_0009/README.md) | [R10 0 ohm](https://oom.lt/electronic_resistor_0402_0_ohm) · R8 DNP (unmatched) · [R7 33K](https://oom.lt/electronic_resistor_0402_33000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-2"></a>
### Motion sensor · U1 · LPY5XXX

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lpy5xxx](../../navigation/functional_block/sensor/motion/lpy5xxx/README.md) / [example_0001](../functional_block_sensor_motion_lpy5xxx/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND<br>↳ Local bypass · C4 10uF · 3.3V to GND | U1 LPY5XXX (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-3"></a>
### Pulldown · 3 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pulldown · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0014](../functional_block_configuration_pulldown/example/example_0014/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B6 · Pulldown · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0015](../functional_block_configuration_pulldown/example/example_0015/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Pulldown · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0016](../functional_block_configuration_pulldown/example/example_0016/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-4"></a>
### Power and data header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1734](../functional_block_connector_header/example/example_1734/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-5"></a>
### Data only header · JP2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1735](../functional_block_connector_header/example/example_1735/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

LPY503AL project has LPY5XXX family value. Confirm exact variant. R5 and R8 are DNP. The 1X taps feed 4X inputs.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B8) | Gyro outputs | XOUT-4X and ZOUT-4X reach U1 directly with VREF, 3.3V and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Gyro taps | Filtered XOUT-1X and ZOUT-1X join HP, PD and ST controls on this row. |
<!-- catalogue-blocks:end -->
