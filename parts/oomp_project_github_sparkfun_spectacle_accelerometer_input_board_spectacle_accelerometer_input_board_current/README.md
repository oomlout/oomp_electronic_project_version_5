# Hardware/Spectacle_Accelerometer_Input_Board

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

OOMP matched **32 of 38 eligible references (84.2%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 47 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C8, C9, C10 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J4 | 2 | [`electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs`](https://oom.lt/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R7 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_0_27_ohm`](https://oom.lt/electronic_resistor_0603_0_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R8, R9 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_sensor_accelerometer_lga_14_analog_devices_adxl345`](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4, U5 | 2 | [`electronic_ic_logic_single_bilateral_switch_sot_23_5_texas_instruments_sn74lvc1g66dbvr`](https://oom.lt/electronic_ic_logic_single_bilateral_switch_sot_23_5_texas_instruments_sn74lvc1g66dbvr) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D4 | PESD1CAN | SOT23-3 | Component family was inferred, but package size was not. |
| D5 | PESD1CAN | SOT23-3 | Component family was inferred, but package size was not. |
| SW1 | SWITCH_SPST_4_PINRECT | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_SPST_4_PINRECT | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | CY8C4146LQI-S422 | QFN-32 | No supported OOMP component family could be inferred. |
| U2 | 3.3V/150mA | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Spectacle_Accelerometer_Input_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [motion](../../navigation/board_pattern/sensor/motion/README.md) / [acceleration](../../navigation/board_pattern/sensor/motion/acceleration/README.md) / [example_0017](../board_pattern_sensor_motion_acceleration/example/example_0017/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spectacle Accelerometer Input Board modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0410/README.md) · [UART](../interface_digital_uart/example/example_0214/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0188/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0324/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0361/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0232/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0368/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0315/README.md) |

**Still to verify** · U4/U5 switched by I2C_OUT_EN. Separate internal sensor bus. 13 U1 singleton copper nets disagree with NC, including three routed stubs.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Indicator](#circuit-2) | [Activity](#circuit-3) | [Linear regulator](#circuit-4) | [Motion sensor](#circuit-5) | [Capacitor](#circuit-6) | [Rail bias](#circuit-7) | [Switch](#circuit-8) | [Contact](#circuit-9) | [UART header](#circuit-10) | [SWD header](#circuit-11) | [Switch](#circuit-12) | [Transient suppression](#circuit-13) | [Device](#circuit-14)

<a name="circuit-1"></a>
### Pullups · I²C · 2 × 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0199](../functional_block_communication_i2c_pullups/example/example_0199/README.md) | [R3 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |
| [B4 · Pullups · I²C · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0200](../functional_block_communication_i2c_pullups/example/example_0200/README.md) | [R8 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R9 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-2"></a>
### Indicator · D2 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0240](../functional_block_indicator_status_power/example/example_0240/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Activity · D3 · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0585](../functional_block_indicator_activity/example/example_0585/README.md) | [D3 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U2 · 3.3V/150mA

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic520533](../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) / [example_0006](../functional_block_power_supply_linear_regulator_mic520533/example/example_0006/README.md)<br>↳ Input bypass · C5 2.2uF · VIN to GND<br>↳ Input bypass · C6 0.1uF · VIN to GND | U2 3.3V/150mA (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-5"></a>
### Motion sensor · U3 · ADXL345

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motion sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl345](../../navigation/functional_block/sensor/motion/adxl345/README.md) / [example_0002](../functional_block_sensor_motion_adxl345/example/example_0002/README.md)<br>↳ Local bypass · C7 10uF · 3.3V to GND<br>↳ Local bypass · C8 0.1uF · 3.3V to GND | [U3 ADXL345](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) |

<a name="circuit-6"></a>
### Capacitor · C1 · 2.2uF

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1123](../functional_block_analog_capacitor/example/example_1123/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-7"></a>
### Rail bias · 2 × 10K · 0.27

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1326](../functional_block_analog_rail_bias/example/example_1326/README.md) | [R2 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) |
| [B9 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1328](../functional_block_analog_rail_bias/example/example_1328/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1327](../functional_block_analog_rail_bias/example/example_1327/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-8"></a>
### Switch · 2 × SN74LVC1G66

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [sn74lvc1g66](../../navigation/functional_block/analog/switch/sn74lvc1g66/README.md) / [example_0001](../functional_block_analog_switch_sn74lvc1g66/example/example_0001/README.md)<br>↳ Local bypass · C9 0.1uF · VIN to GND (inferred, 2.54 mm) | [U4 SN74LVC1G66](https://oom.lt/electronic_ic_logic_single_bilateral_switch_sot_23_5_texas_instruments_sn74lvc1g66dbvr) |
| [B22 · Local bypass for U4 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1120](../functional_block_power_supply_bypass/example/example_1120/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B12 · Switch · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [sn74lvc1g66](../../navigation/functional_block/analog/switch/sn74lvc1g66/README.md) / [example_0002](../functional_block_analog_switch_sn74lvc1g66/example/example_0002/README.md)<br>↳ Local bypass · C10 0.1uF · VIN to GND (inferred, 2.54 mm) | [U5 SN74LVC1G66](https://oom.lt/electronic_ic_logic_single_bilateral_switch_sot_23_5_texas_instruments_sn74lvc1g66dbvr) |
| [B19 · Local bypass for U5 (inferred) · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1117](../functional_block_power_supply_bypass/example/example_1117/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-9"></a>
### Contact · 2 × AUDIO_JACK_TRRSSMD_RA

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Contact · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0187](../functional_block_connector_contact/example/example_0187/README.md) | [J3 AUDIO_JACK_TRRSSMD_RA](https://oom.lt/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs) |
| [B14 · Contact · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0188](../functional_block_connector_contact/example/example_0188/README.md) | [J4 AUDIO_JACK_TRRSSMD_RA](https://oom.lt/electronic_connector_audio_jack_surface_mount_right_angle_trrs_3_5_mm_audio_jack_3_5_mm_trrs) |

<a name="circuit-10"></a>
### UART header · J5 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · UART header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1992](../functional_block_connector_header/example/example_1992/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J5 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-11"></a>
### SWD header · J1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · SWD header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1993](../functional_block_connector_header/example/example_1993/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [swd](../../navigation/functional_block/connector/swd/README.md) / [header](../../navigation/functional_block/connector/swd/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | [J1 M05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-12"></a>
### Switch · 2 × SWITCH_SPST_4_PINRECT

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0538](../functional_block_input_switch/example/example_0538/README.md) | SW1 SWITCH_SPST_4_PINRECT (unmatched) |
| [B18 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0539](../functional_block_input_switch/example/example_0539/README.md) | SW2 SWITCH_SPST_4_PINRECT (unmatched) |

<a name="circuit-13"></a>
### Transient suppression · 2 × PESD1CAN

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Transient suppression · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0053](../functional_block_protection_transient_suppression/example/example_0053/README.md) | D4 PESD1CAN (unmatched) |
| [B25 · Transient suppression · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0054](../functional_block_protection_transient_suppression/example/example_0054/README.md) | D5 PESD1CAN (unmatched) |

<a name="circuit-14"></a>
### Device · U1 · CY8C4146LQI-S422

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Device · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0127](../functional_block_unresolved_device/example/example_0127/README.md)<br>↳ Local bypass · C2 1.0uF · 3.3V to GND (inferred, 2.06 mm)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 2.10 mm)<br>↳ Local bypass · C4 0.1uF · VCC to GND (inferred, 2.20 mm) | U1 CY8C4146LQI-S422 (unmatched) |
| [B23 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1121](../functional_block_power_supply_bypass/example/example_1121/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B20 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1118](../functional_block_power_supply_bypass/example/example_1118/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1119](../functional_block_power_supply_bypass/example/example_1119/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 140 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U4/U5 switched by I2C_OUT_EN. Separate internal sensor bus. 13 U1 singleton copper nets disagree with NC, including three routed stubs.
<!-- catalogue-blocks:end -->
