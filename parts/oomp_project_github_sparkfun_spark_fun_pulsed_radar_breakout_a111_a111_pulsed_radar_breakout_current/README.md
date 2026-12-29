# Hardware/A111_Pulsed_Radar_Breakout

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

OOMP matched **15 of 19 eligible references (78.9%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 61 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C7 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C6, C8, C9, C10 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J4 | RASPBERRYPI-26-PIN-GPIO | 2X13 | No supported OOMP component family could be inferred. |
| U1 | A111 | A111 | No supported OOMP component family could be inferred. |
| U4 | TXB0108DQSR | UFDFN-20 | No supported OOMP component family could be inferred. |
| Y1 | 26MHz | CRYSTAL-SMD-3.2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Pulsed_Radar_Breakout_A111)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [radar](../../navigation/board_pattern/sensor/radar/README.md) / [example_0001](../board_pattern_sensor_radar/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="A111 Pulsed Radar Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0061/README.md) |
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0090/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0092/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0120/README.md) |

[Crystal network](#circuit-1) | [Linear regulator](#circuit-2) | [Radar sensor](#circuit-3) | [Rail bias](#circuit-4) | [Supply select](#circuit-5) | [SPI header](#circuit-6) | [SPI header](#circuit-7) | [Txb0108](#circuit-8)

<a name="circuit-1"></a>
### Crystal network · Y1 · 26MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0015](../functional_block_clock_crystal_network/example/example_0015/README.md) | Y1 26MHz (unmatched) · [C3 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) · [C4 10pF](https://oom.lt/electronic_capacitor_0603_10_pico_farad) |

<a name="circuit-2"></a>
### Linear regulator · U2 · AP2127K-1.8V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2127](../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) / [example_0028](../functional_block_power_supply_linear_regulator_ap2127/example/example_0028/README.md)<br>↳ Input bypass · C9 1.0uF · VIN to GND<br>↳ Output bypass · C10 1.0uF · 1.8V to GND | [U2 AP2127K-1.8V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_diodes_incorporated_ap2127k_1_8trg1) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Radar sensor · U1 · A111

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Radar sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [radar](../../navigation/functional_block/sensor/radar/README.md) / [a111](../../navigation/functional_block/sensor/radar/a111/README.md) / [example_0001](../functional_block_sensor_radar_a111/example/example_0001/README.md) | U1 A111 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · R1 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1020](../functional_block_analog_rail_bias/example/example_1020/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-5"></a>
### Supply select · BYP0 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Supply select · BYP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0014](../functional_block_configuration_supply_select/example/example_0014/README.md) | BYP0 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-6"></a>
### SPI header · J1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · SPI header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [breakout](../../navigation/functional_block/connector/header/breakout/README.md) / [example_0001](../functional_block_connector_header_breakout/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J1 CONN_09NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-7"></a>
### SPI header · J4 · 2 × 13 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B7 · SPI header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [raspberry_pi](../../navigation/functional_block/connector/header/raspberry_pi/README.md) / [example_0016](../functional_block_connector_header_raspberry_pi/example/example_0016/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | J4 RASPBERRYPI-26-PIN-GPIO (unmatched) |

<a name="circuit-8"></a>
### Txb0108 · U4 · TXB0108DQSR

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Txb0108 · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [example_0003](../functional_block_level_translation_integrated_txb0108/example/example_0003/README.md) | U4 TXB0108DQSR (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and J4 parallel the radar interface. BYP0 can join VIN and VCCIO. U4 translates six signals to the 1.8V domain.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 136 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B6) | Radar host | MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B7) | Radar host | MISO, MOSI, SCLK, CS, ENABLE and INTERRUPT cross U4. Check BYP0 before supplying VIN and VCCIO. |
<!-- catalogue-blocks:end -->
