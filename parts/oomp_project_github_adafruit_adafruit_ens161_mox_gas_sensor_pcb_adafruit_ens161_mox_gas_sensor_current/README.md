# Adafruit ENS161 MOX Gas Sensor rev A

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **16 of 18 eligible references (88.9%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 41 footprints. The last render placed 12 component models. Check model coverage for X1, U1, D2, Q2. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2 | 1 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1, R4, R5 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| U$1, U$17 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | AP7312-1833 | SOT23-6 | No supported OOMP component family could be inferred. |
| X1 | ENS161 | ENS160 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **254 DRC violations** (14 errors and 240 warnings) and **22 unconnected items**. 4 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ENS161-MOX-Gas-Sensor-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [environmental](../../navigation/board_pattern/sensor/environmental/README.md) / [air_quality](../../navigation/board_pattern/sensor/environmental/air_quality/README.md) / [example_0010](../board_pattern_sensor_environmental_air_quality/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ENS161 MOX Gas Sensor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0735/README.md) · [SPI](../interface_digital_spi/example/example_0320/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0184/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0111/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0592/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0660/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0412/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0579/README.md) |

**Still to verify** · ENS161 / ENS160 · confirm identity before reuse

[I²C · JST SH](#circuit-1) | [Resistor network](#circuit-2) | [Indicator](#circuit-3) | [I²C level shift](#circuit-4) | [Linear regulator](#circuit-5) | [Environmental sensor](#circuit-6) | [Diode](#circuit-7) | [Address bias](#circuit-8) | [Rail bias](#circuit-9) | [Address](#circuit-10) | [1.8V rail bypass](#circuit-11)

<a name="circuit-1"></a>
### I²C · JST SH · CONN3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0145](../functional_block_connector_i2c_stemma_qt/example/example_0145/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP2 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-2"></a>
### Resistor network · R3 · 10K pack

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0224](../functional_block_configuration_resistor_network/example/example_0224/README.md) | [R3 10K pack](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Indicator · D1 · GREEN

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0102](../functional_block_indicator_status_power/example/example_0102/README.md) | [D1 GREEN](https://oom.lt/electronic_led_0603_green) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### I²C level shift · Q2 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · I²C level shift · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0042](../functional_block_level_translation_mosfet_dual_i2c/example/example_0042/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

<a name="circuit-5"></a>
### Linear regulator · U1 · AP7312-1833

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7312](../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) / [example_0007](../functional_block_power_supply_linear_regulator_ap7312/example/example_0007/README.md)<br>↳ Input bypass · C2 10uF · VCC to GND | U1 AP7312-1833 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Environmental sensor · X1 · ENS161

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Environmental sensor · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ens161](../../navigation/functional_block/sensor/environmental/ens161/README.md) / [example_0001](../functional_block_sensor_environmental_ens161/example/example_0001/README.md) | X1 ENS161 (unmatched) |

<a name="circuit-7"></a>
### Diode · D2 · 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0244](../functional_block_analog_diode/example/example_0244/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-8"></a>
### Address bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0023](../functional_block_configuration_address_bias/example/example_0023/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Rail bias · R5 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0537](../functional_block_analog_rail_bias/example/example_0537/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Address · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0095](../functional_block_configuration_address/example/example_0095/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-11"></a>
### 1.8V rail bypass · C4 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 1.8V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0660](../functional_block_power_supply_bypass/example/example_0660/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 69 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

ENS161 / ENS160 · confirm identity before reuse
<!-- catalogue-blocks:end -->
