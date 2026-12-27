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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [analog](../../navigation/board_pattern/sensor_breakout/analog/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/analog/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Gyro Breakout LPY503 AL modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Control filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_42e4be](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_42e4be/README.md) | [C5 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C6 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B2 · X axis filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_42e4be_b2](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_42e4be_b2/README.md) | [R9 0 ohm](https://oom.lt/electronic_resistor_0402_0_ohm) · R5 DNP (unmatched) · [R6 33K](https://oom.lt/electronic_resistor_0402_33000_ohm) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B3 · Z axis filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rc_filter](../../navigation/functional_block/analog/rc_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/rc_filter/sparkfun/README.md) / [spar_42e4be_b3](../../navigation/functional_block/analog/rc_filter/sparkfun/spar_42e4be_b3/README.md) | [R10 0 ohm](https://oom.lt/electronic_resistor_0402_0_ohm) · R8 DNP (unmatched) · [R7 33K](https://oom.lt/electronic_resistor_0402_33000_ohm) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LPY5XXX](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lpy5xxx](../../navigation/functional_block/sensor/motion/lpy5xxx/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/lpy5xxx/sparkfun/README.md) / [spar_42e4be](../../navigation/functional_block/sensor/motion/lpy5xxx/sparkfun/spar_42e4be/README.md) | U1 LPY5XXX (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [sparkfun](../../navigation/functional_block/configuration/pulldown/sparkfun/README.md) / [spar_42e4be](../../navigation/functional_block/configuration/pulldown/sparkfun/spar_42e4be/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B6 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [sparkfun](../../navigation/functional_block/configuration/pulldown/sparkfun/README.md) / [spar_42e4be_b6](../../navigation/functional_block/configuration/pulldown/sparkfun/spar_42e4be_b6/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B7 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [sparkfun](../../navigation/functional_block/configuration/pulldown/sparkfun/README.md) / [spar_42e4be_b7](../../navigation/functional_block/configuration/pulldown/sparkfun/spar_42e4be_b7/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Gyro outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_42e4be](../../navigation/functional_block/connector/header/sparkfun/spar_42e4be/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B9 · Gyro taps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_42e4be_b9](../../navigation/functional_block/connector/header/sparkfun/spar_42e4be_b9/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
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
