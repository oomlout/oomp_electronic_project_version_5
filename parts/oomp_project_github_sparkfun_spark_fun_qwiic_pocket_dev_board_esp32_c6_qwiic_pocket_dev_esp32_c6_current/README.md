# Hardware/Qwiic_Pocket_Dev_ESP32_C6

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **29 of 38 eligible references (76.3%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 97 other references. The PCB contains 96 footprints. The last render placed 25 component models. Check model coverage for U3, U2, D3, J5, BOOT0, Q1, RESET0, U1, J1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R9, R10 | 3 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4 | 3 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8, R11, R12 | 4 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13, R14 | 2 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J1 | USB Female Type C Connector | USB-C-16P_4LAYER-PADS | Component family was inferred, but package size was not. |
| J5 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| RESET0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ESP32-C6-MINI-1 | ESP32-C6-MINI-1 | No supported OOMP component family could be inferred. |
| U2 | RT9080-33GJ5 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Qwiic_Pocket_Dev_Board_ESP32_C6)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0009](../board_pattern_mcu_esp32/example/example_0009/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic Pocket Dev ESP32 C6 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0219/README.md) · [UART](../interface_digital_uart/example/example_0111/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0054/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0097/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0162/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0188/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0123/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0167/README.md) |

[USB](#circuit-1) | [Charger](#circuit-2) | [Activity](#circuit-3) | [Voltage sense](#circuit-4) | [Boot](#circuit-5) | [Reset](#circuit-6) | [Source selection](#circuit-7) | [I²C · JST](#circuit-8) | [Pullups · I²C](#circuit-9) | [Indicator](#circuit-10) | [Microcontroller](#circuit-11) | [Linear regulator](#circuit-12) | [Rail bias](#circuit-13) | [Enable bias](#circuit-14) | [Pullup](#circuit-15) | [Strap](#circuit-16) | [Power · JST](#circuit-17) | [GPIO header](#circuit-18) | [UART header](#circuit-19) | [USB](#circuit-20) | [V_USB rail bypass](#circuit-21) | [V_BATT rail bypass](#circuit-22) | [Test contacts](#circuit-23)

<a name="circuit-1"></a>
### USB · R6 · 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0020](../functional_block_communication_usb_cc_pulldown/example/example_0020/README.md) | [R6 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) · [R5 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-2"></a>
### Charger · U3 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0041](../functional_block_battery_charger_mcp73831/example/example_0041/README.md) | U3 MCP73831 (unmatched) · [R10 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |

<a name="circuit-3"></a>
### Activity · Yellow · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0466](../functional_block_indicator_activity/example/example_0466/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R9 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · CHG0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B10 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0467](../functional_block_indicator_activity/example/example_0467/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R2 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-4"></a>
### Voltage sense · R13 · 1M

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Voltage sense · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [voltage_sense](../../navigation/functional_block/battery/voltage_sense/README.md) / [example_0012](../functional_block_battery_voltage_sense/example/example_0012/README.md) | [R13 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) · [R14 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

<a name="circuit-5"></a>
### Boot · BOOT0 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Boot · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0022](../functional_block_programming_boot/example/example_0022/README.md) | BOOT0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · C6 DNP (unmatched) |

<a name="circuit-6"></a>
### Reset · RESET0 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Reset · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0127](../functional_block_programming_reset/example/example_0127/README.md) | RESET0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) · [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

<a name="circuit-7"></a>
### Source selection · Q1 · 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Source selection · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [example_0005](../functional_block_power_supply_source_selection/example/example_0005/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) · D3 1A/23V/620mV (unmatched) |

<a name="circuit-8"></a>
### I²C · JST · J4 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0052](../functional_block_connector_i2c_qwiic/example/example_0052/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-9"></a>
### Pullups · I²C · R3 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Pullups · I²C · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0148](../functional_block_communication_i2c_pullups/example/example_0148/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R4 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-10"></a>
### Indicator · D1 · LED-RED_0603-KB

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0197](../functional_block_indicator_status_power/example/example_0197/README.md) | [D1 LED-RED_0603-KB](https://oom.lt/electronic_led_0603_red) · [R1 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-11"></a>
### Microcontroller · U1 · ESP32-C6-MINI-1

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0043](../functional_block_controller_microcontroller_esp32/example/example_0043/README.md) | U1 ESP32-C6-MINI-1 (unmatched) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-12"></a>
### Linear regulator · U2 · RT9080-33GJ5

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0012](../functional_block_power_supply_linear_regulator_rt9080/example/example_0012/README.md)<br>↳ Input bypass · C1 2.2uF · Net-(Q1-S) to GND | U2 RT9080-33GJ5 (unmatched) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-13"></a>
### Rail bias · R7 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1082](../functional_block_analog_rail_bias/example/example_1082/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-14"></a>
### Enable bias · R8 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Enable bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [example_0007](../functional_block_configuration_enable_bias/example/example_0007/README.md) | [R8 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-15"></a>
### Pullup · R12 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Pullup · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0030](../functional_block_configuration_pullup/example/example_0030/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-16"></a>
### Strap · SHLD0 · JUMPER-SMT_2_NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Strap · SHLD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0575](../functional_block_configuration_strap/example/example_0575/README.md) | SHLD0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-17"></a>
### Power · JST · J5 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power · JST · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0043](../functional_block_connector_battery/example/example_0043/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J5 JST_2MM_MALE (unmatched) |

<a name="circuit-18"></a>
### GPIO header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1641](../functional_block_connector_header/example/example_1641/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-19"></a>
### UART header · J3 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · UART header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1642](../functional_block_connector_header/example/example_1642/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [J3 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-20"></a>
### USB · J1 · USB Female Type C Connector

| Circuit and taxonomy | Components |
|---|---|
| [B21 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0220](../functional_block_connector_usb/example/example_0220/README.md) | J1 USB Female Type C Connector (unmatched) |

<a name="circuit-21"></a>
### V_USB rail bypass · C3 · 2.2uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · V_USB rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1014](../functional_block_power_supply_bypass/example/example_1014/README.md) | [C3 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-22"></a>
### V_BATT rail bypass · C4 · 2.2uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · V_BATT rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1015](../functional_block_power_supply_bypass/example/example_1015/README.md) | [C4 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-23"></a>
### Test contacts · 4 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0645](../functional_block_test_contact/example/example_0645/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B25 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0646](../functional_block_test_contact/example/example_0646/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B26 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0647](../functional_block_test_contact/example/example_0647/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B27 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0725](../functional_block_test_contact/example/example_0725/README.md) | TP4 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J2 and J3 expose GPIO, TX, RX and supply rails. J4 reaches IO6 and IO7. IO12 and IO13 carry USB. TP3 and TP4 expose boot and EN. IO8 has a separate pull-up.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 169 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Connect external digital inputs or outputs · Exposes 3.3V, GND, IO2, IO3, IO4, IO5 · connects to U1 ESP32-C6-MINI-1 |
| [J3](oomp_normalized/presentation/functional_blocks.html#B20) | UART serial | Connect serial transmit and receive lines · Exposes IO16/TX, IO17/RX, IO18, IO19, V_BATT, V_USB · connects to U1 ESP32-C6-MINI-1 |
<!-- catalogue-blocks:end -->
