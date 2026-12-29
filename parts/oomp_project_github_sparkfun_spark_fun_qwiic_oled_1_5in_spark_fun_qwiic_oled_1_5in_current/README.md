# Hardware/SparkFun_Qwiic_OLED_1.5in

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

OOMP matched **23 of 27 eligible references (85.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 74 other references. The PCB contains 72 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5 | 3 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) | Generic value, symbol and footprint agree with the populated matching rule; no manufacturer or MPN was supplied. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_18000_ohm`](https://oom.lt/electronic_resistor_0603_18000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_2100_ohm`](https://oom.lt/electronic_resistor_0603_2100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_549000_ohm`](https://oom.lt/electronic_resistor_0603_549000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R10, R11 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| ST1, ST2, ST3, ST4 | 4 | [`mechanical_mounting_hole_3_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | PMEG4005EJ | SparkFun-Semiconductor-Standard:SOD-323 | different land dimensions; check diode polarity |
| J4 | Conn_01x24_FPC | SparkFun-Connector:FPC_0.5mm-24 | Component family was inferred, but package size was not. |
| L1 | 10uH | SparkFun-Capacitor:C_0805_2012Metric | The exact normalized component is not present in the OOMP parts directory. |
| U2 | WEO128128ASAP3N00000 | SparkFun-Display:OLED_1.5in_128x128-Folded | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_OLED_1.5in)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_oled_1_5in_spark_fun_qwiic_oled_1_5in_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [oled](../../navigation/board_pattern/display/oled/README.md) / [example_0023](../board_pattern_display_oled/example/example_0023/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="SparkFun Qwiic OLED Display (1.5 in., 128x128) modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0932/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0221/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0438/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0759/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0841/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0531/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0749/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Mode](#circuit-1) | [Switching converter](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Capacitor](#circuit-6) | [Rail bias](#circuit-7) | [Strap](#circuit-8) | [Flex](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Mode · IM1 · IM2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0064](../functional_block_configuration_mode/example/example_0064/README.md) | JP6 IM1 (unmatched) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Mode · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0065](../functional_block_configuration_mode/example/example_0065/README.md) | JP7 IM2 (unmatched) · [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Switching converter · U5 · AP3012

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Switching converter · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0016](../functional_block_power_supply_switching_converter_boost/example/example_0016/README.md)<br>↳ Input bypass · C1 1.0uF · 3.3V to GND (inferred, 1.88 mm) | [U5 AP3012](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1) · L1 10uH (unmatched) · [D2 PMEG4005EJ](https://oom.lt/electronic_diode_schottky_sod_323f_nexperia_pmeg4005ej_115) (candidate) · [R1 18k](https://oom.lt/electronic_resistor_0603_18000_ohm) · [R2 2.1k](https://oom.lt/electronic_resistor_0603_2100_ohm) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B12 · Local bypass for U5 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1075](../functional_block_power_supply_bypass/example/example_1075/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0181](../functional_block_connector_i2c_qwiic/example/example_0181/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 Qwiic_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) · [J2 Qwiic_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_black_jst_sm04b_srss_tb) · [J5 Conn_01x07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-4"></a>
### Pullups · I²C · R4 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0323](../functional_block_communication_i2c_pullups/example/example_0323/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP2 I2C (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · Red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0213](../functional_block_indicator_status_power/example/example_0213/README.md) | [D1 Red](https://oom.lt/electronic_led_0603_red) · [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 LED (unmatched) |

<a name="circuit-6"></a>
### Capacitor · C3 · 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1712](../functional_block_analog_capacitor/example/example_1712/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-7"></a>
### Rail bias · 10k · 549k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1997](../functional_block_analog_rail_bias/example/example_1997/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1998](../functional_block_analog_rail_bias/example/example_1998/README.md) | [R6 549k](https://oom.lt/electronic_resistor_0603_549000_ohm) |

<a name="circuit-8"></a>
### Strap · JP3 · ADR

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1049](../functional_block_configuration_strap/example/example_1049/README.md) | JP3 ADR (unmatched) |

<a name="circuit-9"></a>
### Flex · J4 · Conn_01x24_FPC

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Flex · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0035](../functional_block_connector_flex/example/example_0035/README.md) | J4 Conn_01x24_FPC (unmatched) |

<a name="circuit-10"></a>
### 3.3V rail bypass · C4 · 4.7uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1389](../functional_block_power_supply_bypass/example/example_1389/README.md) | [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · TP1 · 1.0mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e95960&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1130](../functional_block_test_contact/example/example_1130/README.md) | TP1 1.0mm (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP6 and JP7 select interfaces at J4 pins 19 and 18. JP3 biases D/C and JP2 selects pull-ups. U5, L1 and D2 feed the named 12V rail at J4 pins 2 and 23.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Selectable OLED bus | SCL/SCK and SDA/SDI reach J4 and both Qwiic ports. D/C, CS and RST reach J4. Check JP6, JP7 and JP2. |

### Component corrections

The original BOM is preserved. Use these corrections when selecting parts.

- D2 — CAD specifies PMEG4005EJ. The BAT54W match is unsupported despite the shared SOD-323 package.
<!-- catalogue-blocks:end -->
