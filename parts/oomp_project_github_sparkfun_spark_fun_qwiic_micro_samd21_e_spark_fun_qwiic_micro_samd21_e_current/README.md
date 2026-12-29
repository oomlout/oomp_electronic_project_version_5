# Hardware/SparkFun_Qwiic_Micro_SAMD21E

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

OOMP matched **21 of 28 eligible references (75.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 78 other references. The PCB contains 80 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3 | 3 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R2, R4 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| J6 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SPDT-SMD-RIGHT-ANGLE | SWITCH_SPST_SMD_A | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U2 | W25Q32FV | SOIC-8 | different contact centres; verify mirrored pin numbering |
| U3 | ATSAMD21E18A-U | QFN-32_SAMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Micro_SAMD21E)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [samd](../../navigation/board_pattern/mcu/samd/README.md) / [example_0020](../board_pattern_mcu_samd/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Qwiic Micro SAMD21 E modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0815/README.md) · [SPI](../interface_digital_spi/example/example_0359/README.md) · [UART](../interface_digital_uart/example/example_0418/README.md) · [USB data](../interface_digital_usb/example/example_0288/README.md) · [SWD](../interface_programming_swd/example/example_0120/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0200/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0222/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0656/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0734/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0487/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0639/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0289/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0256/README.md) |

[Reset](#circuit-1) | [Source selection](#circuit-2) | [I²C · JST](#circuit-3) | [Activity](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Rail bias](#circuit-8) | [Chip select](#circuit-9) | [Power · JST](#circuit-10) | [SPI header](#circuit-11) | [UART header](#circuit-12) | [USB](#circuit-13) | [Flash](#circuit-14) | [3.3V rail bypass](#circuit-15) | [Input switch](#circuit-16) | [Debug port](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### Reset · S2 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0199](../functional_block_programming_reset/example/example_0199/README.md) | S2 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-2"></a>
### Source selection · Q1 · 3.1A/30V/105mΩ

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Source selection · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [example_0010](../functional_block_power_supply_source_selection/example/example_0010/README.md) | [Q1 3.1A/30V/105mΩ](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) · D1 1A/23V/620mV (unmatched) |

<a name="circuit-3"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0164](../functional_block_connector_i2c_qwiic/example/example_0164/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 CONN_041X04_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-4"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0847](../functional_block_indicator_activity/example/example_0847/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-5"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0326](../functional_block_indicator_status_power/example/example_0326/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) · JP1 LED (unmatched) |

<a name="circuit-6"></a>
### Microcontroller · U3 · ATSAMD21E18A-U

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atsamd21e18au](../../navigation/functional_block/controller/microcontroller/atsamd21e18au/README.md) / [example_0001](../functional_block_controller_microcontroller_atsamd21e18au/example/example_0001/README.md) | U3 ATSAMD21E18A-U (unmatched) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

<a name="circuit-7"></a>
### Linear regulator · U1 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0137](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0137/README.md)<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C2 1.0uF · 3.3V to GND | [U1 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-8"></a>
### Rail bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1857](../functional_block_analog_rail_bias/example/example_1857/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-9"></a>
### Chip select · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Chip select · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [chip_select](../../navigation/functional_block/configuration/chip_select/README.md) / [example_0028](../functional_block_configuration_chip_select/example/example_0028/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-10"></a>
### Power · JST · J6 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power · JST · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0043](../functional_block_connector_battery/example/example_0043/README.md)<br>J6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J6 JST_2MM_MALE (unmatched) |

<a name="circuit-11"></a>
### SPI header · J3 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · SPI header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2667](../functional_block_connector_header/example/example_2667/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J3 CONN_07NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-12"></a>
### UART header · J7 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · UART header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [example_0037](../functional_block_connector_uart/example/example_0037/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J7 CONN_021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-13"></a>
### USB · J5 · USB_MICRO-B_HALF_PTH_MILL

| Circuit and taxonomy | Components |
|---|---|
| [B13 · USB · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0346](../functional_block_connector_usb/example/example_0346/README.md) | J5 USB_MICRO-B_HALF_PTH_MILL (unmatched) |

<a name="circuit-14"></a>
### Flash · U2 · W25Q32FV

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Flash · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [flash](../../navigation/functional_block/memory/flash/README.md) / [example_0060](../functional_block_memory_flash/example/example_0060/README.md) | [U2 W25Q32FV](https://oom.lt/electronic_ic_memory_serial_flash_32_megabit_soic_8_wide_winbond_w25q32fvssig) (candidate) |

<a name="circuit-15"></a>
### 3.3V rail bypass · C3 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-16"></a>
### Input switch · S1 · SWITCH-SPDT-SMD-RIGHT-ANGLE

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Input switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [example_0037](../functional_block_power_supply_input_switch/example/example_0037/README.md) | S1 SWITCH-SPDT-SMD-RIGHT-ANGLE (unmatched) |

<a name="circuit-17"></a>
### Debug port · J4 · CONN_041.27MM_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Debug port · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0052](../functional_block_programming_debug_port/example/example_0052/README.md) | [J4 CONN_041.27MM_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-18"></a>
### Test contacts · 3 × TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1047](../functional_block_test_contact/example/example_1047/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
| [B19 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1048](../functional_block_test_contact/example/example_1048/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
| [B20 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1049](../functional_block_test_contact/example/example_1049/README.md) | TP3 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J4 exposes SWD and reset. J7 takes UART, J3 carries DAC, SPI and GPIO, J1/J2 expose I2C. FLASH_CS and the flash data pins are separate from J3. S1 gates VIN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 125 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B3) | I²C access | Connect a controller to the clock and data pair · Exposes 3.3V, GND, SCL, SDA · connects to J1 QWIIC_RIGHT_ANGLE / U3 ATSAMD21E18A-U |
| [J3](oomp_normalized/presentation/functional_blocks.html#B11) | SPI access | Access the synchronous serial bus · Exposes D5, D6, D7, DAC, MISO, MOSI, SCK · connects to U3 ATSAMD21E18A-U |
| [J7](oomp_normalized/presentation/functional_blocks.html#B12) | UART serial | Connect serial transmit and receive lines · Exposes RX, TX · connects to U3 ATSAMD21E18A-U |
<!-- catalogue-blocks:end -->
