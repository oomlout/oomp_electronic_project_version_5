# Hardware/Thing_Plus_ESP32_C6

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **30 of 43 eligible references (69.8%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 135 other references. The PCB contains 125 footprints. The last render placed 25 component models. Check model coverage for RESET0, U1, J1, Q1, J2, Q2, U4, BOOT0, U2, J3, D5, U3, D3, J5. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C7, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J4 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| R1, R5, R7, R8, R11, R13, R14 | 7 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R9, R10 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R12 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U4 | 1 | [`electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10`](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BOOT0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| D3 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D5 | WS2812_2020 | WS2812-2020 | Component family was inferred, but package size was not. |
| J1 | THING_PLUS_LOGICAL | THING_PLUS | No supported OOMP component family could be inferred. |
| J2 | USB_C_4-LAYER_PADS | USB-C-16P_4LAYER-PADS | Component family was inferred, but package size was not. |
| J3 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | MICRO-SDFRICTION | MICROSD_TINY | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| RESET0 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ESP32-C6-WROOM-1-NARROW | ESP32-C6-WROOM-1-NARROW | No supported OOMP component family could be inferred. |
| U2 | RT9080-33GJ5 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_ESP32_C6)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c6_thing_plus_esp32_c6_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0001](../board_pattern_mcu_esp32/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Thing Plus ESP32 C6 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0029/README.md) · [UART](../interface_digital_uart/example/example_0013/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0005/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0013/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0018/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0023/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0019/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0024/README.md) |

[USB configuration](#circuit-1) | [Charger](#circuit-2) | [I²C · JST](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Microcontroller](#circuit-6) | [Linear regulator](#circuit-7) | [Capacitor](#circuit-8) | [Diode](#circuit-9) | [Rail bias](#circuit-10) | [Resistor](#circuit-11) | [Transistor](#circuit-12) | [Fuel gauge](#circuit-13) | [Strap](#circuit-14) | [Power · JST](#circuit-15) | [GPIO header](#circuit-16) | [Status](#circuit-17) | [Switch](#circuit-18) | [Addressable LED](#circuit-19) | [Removable](#circuit-20) | [VOUT rail bypass](#circuit-21)

<a name="circuit-1"></a>
### USB configuration · J2 · USB_C_4-LAYER_PADS

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB configuration · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0187](../functional_block_connector_usb/example/example_0187/README.md) | J2 USB_C_4-LAYER_PADS (unmatched) · [R2 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-2"></a>
### Charger · U3 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0026](../functional_block_battery_charger/example/example_0026/README.md) | U3 MCP73831 (unmatched) · [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### I²C · JST · J4 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I²C · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0052](../functional_block_connector_i2c_qwiic/example/example_0052/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | [J4 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-4"></a>
### Pullups · I²C · R12 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0105](../functional_block_communication_i2c_pullups/example/example_0105/README.md) | [R12 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · LED-RED_0603-KB

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0159](../functional_block_indicator_status_power/example/example_0159/README.md) | [D1 LED-RED_0603-KB](https://oom.lt/electronic_led_0603_red) · [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Microcontroller · U1 · ESP32-C6-WROOM-1-NARROW

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp32](../../navigation/functional_block/controller/microcontroller/esp32/README.md) / [example_0038](../functional_block_controller_microcontroller_esp32/example/example_0038/README.md) | U1 ESP32-C6-WROOM-1-NARROW (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U2 · RT9080-33GJ5

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [rt9080](../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) / [example_0010](../functional_block_power_supply_linear_regulator_rt9080/example/example_0010/README.md)<br>↳ Output bypass · C2 2.2uF · 3.3V to GND | U2 RT9080-33GJ5 (unmatched) · [C2 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-8"></a>
### Capacitor · 3 × 2.2uF · 2 × 0.1uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0771](../functional_block_analog_capacitor/example/example_0771/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0776](../functional_block_analog_capacitor/example/example_0776/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0772](../functional_block_analog_capacitor/example/example_0772/README.md) | [C1 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B11 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0773](../functional_block_analog_capacitor/example/example_0773/README.md) | [C3 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B12 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0774](../functional_block_analog_capacitor/example/example_0774/README.md) | [C4 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B13 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0775](../functional_block_analog_capacitor/example/example_0775/README.md) | C6 DNP (unmatched) |

<a name="circuit-9"></a>
### Diode · D3 · 1A/23V/620mV

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0608](../functional_block_analog_diode/example/example_0608/README.md) | D3 1A/23V/620mV (unmatched) |

<a name="circuit-10"></a>
### Rail bias · 6 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0834](../functional_block_analog_rail_bias/example/example_0834/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B16 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0835](../functional_block_analog_rail_bias/example/example_0835/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B17 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0836](../functional_block_analog_rail_bias/example/example_0836/README.md) | [R13 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B18 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0837](../functional_block_analog_rail_bias/example/example_0837/README.md) | [R14 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B19 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0838](../functional_block_analog_rail_bias/example/example_0838/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B20 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0839](../functional_block_analog_rail_bias/example/example_0839/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-11"></a>
### Resistor · 100k · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0462](../functional_block_analog_resistor/example/example_0462/README.md) | [R8 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B22 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0463](../functional_block_analog_resistor/example/example_0463/README.md) | [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-12"></a>
### Transistor · 2 × 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0145](../functional_block_analog_transistor/example/example_0145/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) |
| [B24 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0146](../functional_block_analog_transistor/example/example_0146/README.md) | Q2 20V/4.2A/52mΩ/1.4W (unmatched) |

<a name="circuit-13"></a>
### Fuel gauge · U4 · MAX17048

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Fuel gauge · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [fuel_gauge](../../navigation/functional_block/battery/fuel_gauge/README.md) / [example_0010](../functional_block_battery_fuel_gauge/example/example_0010/README.md) | [U4 MAX17048](https://oom.lt/electronic_ic_power_management_battery_fuel_gauge_tdfn_8_maxim_max17048g_plus_t10) |

<a name="circuit-14"></a>
### Strap · 4 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-COMBO_2_NC_TRACE + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Strap · MEAS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0462](../functional_block_configuration_strap/example/example_0462/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B27 · Strap · ALRT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0463](../functional_block_configuration_strap/example/example_0463/README.md) | ALRT0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B28 · Strap · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0464](../functional_block_configuration_strap/example/example_0464/README.md) | CHG0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B29 · Strap · SD_DET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0465](../functional_block_configuration_strap/example/example_0465/README.md) | SD_DET0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B30 · Strap · SHLD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0575](../functional_block_configuration_strap/example/example_0575/README.md) | SHLD0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B31 · Strap · RGB0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0466](../functional_block_configuration_strap/example/example_0466/README.md) | RGB0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B32 · Strap · LP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0467](../functional_block_configuration_strap/example/example_0467/README.md) | LP0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-15"></a>
### Power · JST · J3 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Power · JST · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0043](../functional_block_connector_battery/example/example_0043/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 JST_2MM_MALE (unmatched) |

<a name="circuit-16"></a>
### GPIO header · J1 · 28 pads

| Circuit and taxonomy | Components |
|---|---|
| [B34 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [thing_plus](../../navigation/functional_block/connector/header/thing_plus/README.md) / [example_0001](../functional_block_connector_header_thing_plus/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | J1 THING_PLUS_LOGICAL (unmatched) |

<a name="circuit-17"></a>
### Status · D4 · Yellow

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B35 · Status · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0362](../functional_block_indicator_status/example/example_0362/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) |

<a name="circuit-18"></a>
### Switch · 2 × MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM

| Circuit and taxonomy | Components |
|---|---|
| [B36 · Switch · BOOT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0446](../functional_block_input_switch/example/example_0446/README.md) | BOOT0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) |
| [B37 · Switch · RESET0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0447](../functional_block_input_switch/example/example_0447/README.md) | RESET0 MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM (unmatched) |

<a name="circuit-19"></a>
### Addressable LED · D5 · WS2812_2020

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Addressable LED · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [addressable_led](../../navigation/functional_block/lighting/addressable_led/README.md) / [ws2812](../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) / [example_0079](../functional_block_lighting_addressable_led_ws2812/example/example_0079/README.md) | D5 WS2812_2020 (unmatched) |

<a name="circuit-20"></a>
### Removable · J5 · MICRO-SDFRICTION

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Removable · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0058](../functional_block_memory_removable/example/example_0058/README.md) | J5 MICRO-SDFRICTION (unmatched) |

<a name="circuit-21"></a>
### VOUT rail bypass · 0.1uF · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B40 · VOUT rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0933](../functional_block_power_supply_bypass/example/example_0933/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B41 · VOUT rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=073941&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0934](../functional_block_power_supply_bypass/example/example_0934/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Q2 switches 3.3V to J5 VOUT. Q1 handles battery selection. Check SD_DET and LP links. USB goes to U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 211 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B34) | Thing Plus I/O | IO6 and IO7 parallel J4. IO18 to IO21 reach J5. IO16/TX, IO17/RX and LED_DO are separate. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[D5](oomp_normalized/presentation/functional_blocks.html#B38)

Input side · J1.4, U1.21

Output side · RGB0.2
<!-- catalogue-blocks:end -->
