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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [magnetic](../../navigation/board_pattern/sensor/magnetic/README.md) / [compass](../../navigation/board_pattern/sensor/magnetic/compass/README.md) / [example_0004](../board_pattern_sensor_magnetic_compass/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="LSM303 breakout board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0600/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0281/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0535/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0359/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0469/README.md) |

[Motion sensor](#circuit-1) | [Bus channel](#circuit-2) | [Linear regulator](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Address](#circuit-6) | [I²C header](#circuit-7) | [Power and data header](#circuit-8)

<a name="circuit-1"></a>
### Motion sensor · U1 · LSM303DLHSMD

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm303dlh](../../navigation/functional_block/sensor/motion/lsm303dlh/README.md) / [example_0001](../functional_block_sensor_motion_lsm303dlh/example/example_0001/README.md)<br>↳ Local bypass · C1 10uF · 3.3V to GND | U1 LSM303DLHSMD (unmatched) · [C3 0.22uF](https://oom.lt/electronic_capacitor_0402_220_nano_farad) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

<a name="circuit-2"></a>
### Bus channel · 2 × MOSFET-N-CH

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0101](../functional_block_level_translation_mosfet_bus_channel/example/example_0101/README.md) | Q1 MOSFET-N-CH (unmatched) · [R1 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R3 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0102](../functional_block_level_translation_mosfet_bus_channel/example/example_0102/README.md) | Q2 MOSFET-N-CH (unmatched) · [R2 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · 1.8V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0094](../functional_block_power_supply_linear_regulator/example/example_0094/README.md)<br>↳ Output bypass · C5 2.2uF · 1.8V to GND | U2 1.8V (unmatched) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U3 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0095](../functional_block_power_supply_linear_regulator/example/example_0095/README.md)<br>↳ Output bypass · C2 0.1uF · 3.3V to GND<br>↳ Output bypass · C6 2.2uF · 3.3V to GND | U3 3.3V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · 2 × 470pF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1395](../functional_block_analog_capacitor/example/example_1395/README.md) | [C7 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |
| [B7 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1396](../functional_block_analog_capacitor/example/example_1396/README.md) | [C8 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |

<a name="circuit-6"></a>
### Address · SJ1 · SOLDERJUMPER_2WAYPASTE2&amp;3

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0218](../functional_block_configuration_address/example/example_0218/README.md) | SJ1 SOLDERJUMPER_2WAYPASTE2&amp;3 (unmatched) |

<a name="circuit-7"></a>
### I²C header · JP2 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2371](../functional_block_connector_header/example/example_2371/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Power and data header · JP5 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2372](../functional_block_connector_header/example/example_2372/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP5 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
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
