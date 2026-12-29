# Hardware/RedBot Accelerometer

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7, R8, R9, R10 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP2 | M03X2FEMALE_SMD | 2X3_SMD | No supported OOMP component family could be inferred. |
| Q1 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| U1 | MMA8452Q | QFN-16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBot_Accelerometer)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_bot_accelerometer_red_bot_accelerometer_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0015](../board_pattern_sensor_motion_acceleration/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Red Bot Accelerometer modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0340/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0152/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0298/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0210/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0265/README.md) |

[Pullups · I²C](#circuit-1) | [Bus channel](#circuit-2) | [Linear regulator](#circuit-3) | [Motion sensor](#circuit-4) | [Capacitor](#circuit-5) | [Address bias](#circuit-6) | [Contact](#circuit-7)

<a name="circuit-1"></a>
### Pullups · I²C · R10 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0182](../functional_block_communication_i2c_pullups/example/example_0182/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-2"></a>
### Bus channel · 2 × 220mA/50V/3.5Ω

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0083](../functional_block_level_translation_mosfet_bus_channel/example/example_0083/README.md) | Q1 220mA/50V/3.5Ω (unmatched) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0084](../functional_block_level_translation_mosfet_bus_channel/example/example_0084/README.md) | Q2 220mA/50V/3.5Ω (unmatched) · [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Linear regulator · U2 · MIC5205-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic520533](../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_mic520533/example/example_0004/README.md)<br>↳ Output bypass · C2 4.7uF · 3.3V to GND | [U2 MIC5205-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5205_3_3ym5_tr) · [C2 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-4"></a>
### Motion sensor · U1 · MMA8452Q

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Motion sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [mma8452](../../navigation/functional_block/sensor/motion/mma8452/README.md) / [example_0001](../functional_block_sensor_motion_mma8452/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND | U1 MMA8452Q (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-5"></a>
### Capacitor · C3 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1054](../functional_block_analog_capacitor/example/example_1054/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Address bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Address bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0049](../functional_block_configuration_address_bias/example/example_0049/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Contact · M03X2FEMALE_SMD · M03X2SMT

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Contact · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0164](../functional_block_connector_contact/example/example_0164/README.md) | JP2 M03X2FEMALE_SMD (unmatched) |
| [B9 · Contact · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0165](../functional_block_connector_contact/example/example_0165/README.md) | JP1 M03X2SMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
