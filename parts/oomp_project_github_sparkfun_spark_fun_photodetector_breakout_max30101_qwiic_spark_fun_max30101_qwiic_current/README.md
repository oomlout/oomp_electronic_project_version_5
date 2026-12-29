# Hardware/SparkFun_MAX30101_Qwiic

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

OOMP matched **27 of 32 eligible references (84.4%)**. Those matches cover 14 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C8 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5, C7 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J5 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_750000_ohm`](https://oom.lt/electronic_resistor_0603_750000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R15, R16, R17 | 4 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj`](https://oom.lt/electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| L1 | 2.2μH | 0806 | Component family was inferred, but package size was not. |
| Q6 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| Q8 | 20V/0.2A/8MHz/1.2Ω/1Vth | SOT-416FL | Component family was inferred, but package size was not. |
| U1 | 1.8V/100mA | SC70 | No supported OOMP component family could be inferred. |
| U2 | MAX30101EFD | 14_PIN_OESIP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Photodetector_Breakout_MAX30101_Qwiic)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [heart_rate](../../navigation/board_pattern/sensor/heart_rate/README.md) / [optical](../../navigation/board_pattern/sensor/heart_rate/optical/README.md) / [example_0002](../board_pattern_sensor_heart_rate_optical/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun MAX30101 Qwiic modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0465/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0109/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0212/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0363/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0407/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0265/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0418/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0279/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0361/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [I²C level shift](#circuit-2) | [I²C · JST](#circuit-3) | [Indicator](#circuit-4) | [Linear regulator](#circuit-5) | [Optical sensor](#circuit-6) | [Resistor](#circuit-7) | [Strap](#circuit-8) | [Power header](#circuit-9) | [Data only header](#circuit-10)

<a name="circuit-1"></a>
### Switching converter · U3 · PAM2401

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [pam2401](../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) / [example_0002](../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md)<br>↳ Input bypass · C2 10uF · 3.3V to GND (inferred, 2.56 mm)<br>↳ Input bypass · C5 10uF · 3.3V to GND<br>↳ Output bypass · C6 22uF · 5V to GND<br>↳ Output bypass · C7 10uF · 5V to GND | [U3 PAM2401](https://oom.lt/electronic_ic_power_management_boost_converter_msop_8_diodes_incorporated_pam2401scadj) · L1 2.2μH (unmatched) · [R1 750K](https://oom.lt/electronic_resistor_0603_750000_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C6 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B11 · Local bypass for U3 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-2"></a>
### I²C level shift · Q6 · 20V/0.2A/8MHz/1.2Ω/1Vth

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C level shift · Q6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0057](../functional_block_level_translation_mosfet_dual_i2c/example/example_0057/README.md) | Q6 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · Q8 20V/0.2A/8MHz/1.2Ω/1Vth (unmatched) · [R14 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R15 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R16 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R17 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · JP4 I2C PU (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0047](../functional_block_connector_i2c_qwiic/example/example_0047/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J3 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J5 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J1 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0208](../functional_block_indicator_status_power/example/example_0208/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 LED (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U1 · 1.8V/100mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sp6214](../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) / [example_0005](../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md)<br>↳ Input bypass · C1 0.1uF · 3.3V to GND<br>↳ Output bypass · C3 0.1uF · 1.8V to GND<br>↳ Output bypass · C4 10uF · 1.8V to GND | U1 1.8V/100mA (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-6"></a>
### Optical sensor · U2 · MAX30101EFD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Optical sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [max30101](../../navigation/functional_block/sensor/optical/max30101/README.md) / [example_0002](../functional_block_sensor_optical_max30101/example/example_0002/README.md)<br>↳ Local bypass · C8 0.1uF · 1.8V to GND | U2 MAX30101EFD (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### Resistor · R5 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0844](../functional_block_analog_resistor/example/example_0844/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-8"></a>
### Strap · JP2 · INT

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0738](../functional_block_configuration_strap/example/example_0738/README.md) | JP2 INT (unmatched) |

<a name="circuit-9"></a>
### Power header · J2 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Power header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2080](../functional_block_connector_header/example/example_2080/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [J2 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### Data only header · J4 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Data only header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2484](../functional_block_connector_header/example/example_2484/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J4 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

MAX30101 VDD uses 1.8V while both LED supply contacts use boosted 5V. Q6 and Q8 translate the bus. JP2 selects INT bias.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 90 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B3) | Optical bus | SCL and SDA reach Q6 and Q8 on the 3.3V side. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | Logic supply | 1.8V reaches U2 VDD and both MOSFET gates. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B10) | Sensor alert | INT reaches U2 and R5 toward JP2. |
<!-- catalogue-blocks:end -->
