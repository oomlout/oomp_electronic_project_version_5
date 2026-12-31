# Adafruit ICM20948

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 22 eligible references (95.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 30 footprints. The last render placed 13 component models. Check model coverage for D2, Q2, U1, U$21, Q3. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C7 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONN3, CONN4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Q2, Q3 | 2 | [`electronic_transistor_sot_363_6_mosfet_n_channel_dual`](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| R1 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2 | 1 | [`electronic_resistor_array_4_x_0603_convex_4700_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_4700_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R3 | 1 | [`electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | placed |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_microchip_mic5225_1_8ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_microchip_mic5225_1_8ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U$38, U$39, U$41, U$42 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U$21 | MPU-9250_ICM20948 | QFN24_3MM_NOEP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **229 DRC violations** (77 errors and 152 warnings) and **20 unconnected items**. 5 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-ICM20948-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [imu](../../navigation/board_pattern/sensor/motion/imu/README.md) / [nine_axis](../../navigation/board_pattern/sensor/motion/imu/nine_axis/README.md) / [example_0016](../board_pattern_sensor_motion_imu_nine_axis/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ICM20948 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0765/README.md) |
| [Connector standard](../connector_standard/README.md) | [STEMMA QT](../connector_standard_i2c_stemma_qt/example/example_0193/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0116/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0617/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0688/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0431/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0460/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0600/README.md) |

**Still to verify** · U$21 compound source name MPU-9250_ICM20948. Q2/R2 span INT and SDO/ADR on two domains.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[I²C · JST SH](#circuit-1) | [Resistor network](#circuit-2) | [Indicator](#circuit-3) | [I²C level shift](#circuit-4) | [Linear regulator](#circuit-5) | [Motion sensor](#circuit-6) | [Capacitor](#circuit-7) | [Diode](#circuit-8) | [Rail bias](#circuit-9) | [Transistor](#circuit-10) | [Address](#circuit-11) | [I²C header](#circuit-12)

<a name="circuit-1"></a>
### I²C · JST SH · CONN3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST SH · CONN3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [stemma_qt](../../navigation/functional_block/connector/i2c/stemma_qt/README.md) / [example_0153](../functional_block_connector_i2c_stemma_qt/example/example_0153/README.md)<br>CONN3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>CONN4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [sh](../../navigation/functional_block/connector/i2c/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [CONN3 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [CONN4 STEMMA_I2C_QT](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [JP1 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-2"></a>
### Resistor network · 4.7K · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0234](../functional_block_configuration_resistor_network/example/example_0234/README.md) | [R2 4.7K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_4700_ohm_8_pin) |
| [B3 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0235](../functional_block_configuration_resistor_network/example/example_0235/README.md) | [R3 10K](https://oom.lt/electronic_resistor_array_4_x_0603_convex_10000_ohm_8_pin) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0106](../functional_block_indicator_status_power/example/example_0106/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### I²C level shift · Q3 · BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · I²C level shift · Q3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [dual_i2c](../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) / [example_0043](../functional_block_level_translation_mosfet_dual_i2c/example/example_0043/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

<a name="circuit-5"></a>
### Linear regulator · U1 · MIC5225-1.8V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522518](../../navigation/functional_block/power_supply/linear_regulator/mic522518/README.md) / [example_0001](../functional_block_power_supply_linear_regulator_mic522518/example/example_0001/README.md)<br>↳ Input bypass · C5 10uF · VIN to GND<br>↳ Output bypass · C6 10uF · 1.8V to GND<br>↳ Output bypass · C7 0.1uF · 1.8V to GND (inferred, 3.26 mm) | [U1 MIC5225-1.8V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_1_8_volt_sot_23_5_microchip_mic5225_1_8ym5_tr) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Local bypass for U1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0678](../functional_block_power_supply_bypass/example/example_0678/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-6"></a>
### Motion sensor · U$21 · MPU-9250_ICM20948

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Motion sensor · U$21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [mpu9250](../../navigation/functional_block/sensor/motion/mpu9250/README.md) / [example_0001](../functional_block_sensor_motion_mpu9250/example/example_0001/README.md) | U$21 MPU-9250_ICM20948 (unmatched) |

<a name="circuit-7"></a>
### Capacitor · C3 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0438](../functional_block_analog_capacitor/example/example_0438/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Diode · D2 · 1n4148

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0249](../functional_block_analog_diode/example/example_0249/README.md) | [D2 1n4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-9"></a>
### Rail bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0552](../functional_block_analog_rail_bias/example/example_0552/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-10"></a>
### Transistor · Q2 · BSS138

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0070](../functional_block_analog_transistor/example/example_0070/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_363_6_mosfet_n_channel_dual) |

<a name="circuit-11"></a>
### Address · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0099](../functional_block_configuration_address/example/example_0099/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-12"></a>
### I²C header · JP3 · 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · I²C header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0965](../functional_block_connector_header/example/example_0965/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP3 HEADER-1X670MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 88 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U$21 compound source name MPU-9250_ICM20948. Q2/R2 span INT and SDO/ADR on two domains.
<!-- catalogue-blocks:end -->
