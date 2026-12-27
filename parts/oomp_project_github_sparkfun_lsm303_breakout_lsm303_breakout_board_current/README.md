# Hardware/LSM303 breakout board-v12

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

OOMP matched **14 of 19 eligible references (73.7%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0402_220_nano_farad`](https://oom.lt/electronic_capacitor_0402_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0402_470_pico_farad`](https://oom.lt/electronic_capacitor_0402_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | MOSFET-N-CH | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-N-CH | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | LSM303DLHSMD | LGA28-5X5 | No supported OOMP component family could be inferred. |
| U2 | 1.8V | SC70 | No supported OOMP component family could be inferred. |
| U3 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LSM303_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="LSM303 breakout board modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Level translation](#level-translation-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motion sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm303dlh](../../navigation/functional_block/sensor/motion/lsm303dlh/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/lsm303dlh/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/sensor/motion/lsm303dlh/sparkfun/spar_94bd53/README.md) | U1 LSM303DLHSMD (unmatched) · [C3 0.22uF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · SCL shift](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_94bd53/README.md) | Q1 MOSFET-N-CH (unmatched) · [R1 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B3 · SDA shift](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/README.md) / [spar_94bd53_b3](../../navigation/functional_block/level_translation/mosfet/bus_channel/sparkfun/spar_94bd53_b3/README.md) | Q2 MOSFET-N-CH (unmatched) · [R2 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 1.8V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_94bd53/README.md) | U2 1.8V (unmatched) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |
| [B5 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_94bd53_b5](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_94bd53_b5/README.md) | U3 3.3V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/analog/capacitor/sparkfun/spar_94bd53/README.md) | [C7 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_94bd53_b7](../../navigation/functional_block/analog/capacitor/sparkfun/spar_94bd53_b7/README.md) | [C8 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/configuration/address/sparkfun/spar_94bd53/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE2&amp;3 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Motion bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_94bd53](../../navigation/functional_block/connector/header/sparkfun/spar_94bd53/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Power and alerts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_94bd53_b10](../../navigation/functional_block/connector/header/sparkfun/spar_94bd53_b10/README.md) | [JP5 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 says LSM303DLH. Q1 and Q2 use 1.8V gates. SJ1 can strap SA0 to ground or 3.3V. C7 and C8 return the regulator BP pins.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 73 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B9) | Motion bus | SCL and SDA cross Q1 and Q2. SA0 and DRDY reach U1 directly. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B10) | Power and alerts | VCC and ground feed the regulators. INT1 and INT2 reach U1 directly. |
<!-- catalogue-blocks:end -->
