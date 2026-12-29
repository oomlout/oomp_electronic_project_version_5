# Hardware/DA16200_Thing_Plus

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

OOMP matched **32 of 44 eligible references (72.7%)**. Those matches cover 18 distinct catalogue entries. The matcher excluded 138 other references. The PCB contains 133 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H3, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R8 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R17 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13, R14, R15, R16, R20 | 5 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R18 | 1 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U7 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| D5 | PRTR5V0U2F | SOT886 | Component family was inferred, but package size was not. |
| J2 | THING_PLUS | THING_PLUS | No supported OOMP component family could be inferred. |
| J3 | Qwiic | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J4 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | USB C | USB-C-16P-4LAYER-ISOLATED | Component family was inferred, but package size was not. |
| J7 | CORTEX_JTAG_DEBUG_PTH_NS | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| Q1 | 20V/4.2A/52mΩ/1.4W | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-SPDT-SMD-AYZ0202 | SWITCH_DPDT_SMD_AYZ0202 | check pole mapping |
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | DA16200MOD | XCVR_DA16200MOD-AAC4WA32 | No supported OOMP component family could be inferred. |
| U3 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Thing_Plus_DA16200)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [example_0020](../board_pattern_mcu/example/example_0020/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="DA16200 Thing Plus modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0841/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0206/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0400/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0681/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0759/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0506/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0664/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0300/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0269/README.md) |

[I²C · JST](#circuit-1) | [Pullups · I²C](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Module](#circuit-5) | [Linear regulator](#circuit-6) | [Capacitor](#circuit-7) | [Diode](#circuit-8) | [Rail bias](#circuit-9) | [Resistor](#circuit-10) | [Transistor](#circuit-11) | [Charger](#circuit-12) | [Usb uart](#circuit-13) | [Strap](#circuit-14) | [JTAG header](#circuit-15) | [GPIO header](#circuit-16) | [Power · JST](#circuit-17) | [USB](#circuit-18) | [Switch](#circuit-19) | [Reset bias](#circuit-20) | [Transient suppression](#circuit-21) | [Test contacts](#circuit-22)

<a name="circuit-1"></a>
### I²C · JST · J3 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · I²C · JST · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0170](../functional_block_connector_i2c_qwiic/example/example_0170/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 Qwiic (unmatched) |

<a name="circuit-2"></a>
### Pullups · I²C · R10 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0310](../functional_block_communication_i2c_pullups/example/example_0310/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R17 2.2k](https://oom.lt/electronic_resistor_0402_2200_ohm) · I2C_PU0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### Activity · BLUE · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0867](../functional_block_indicator_activity/example/example_0867/README.md) | [D4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0868](../functional_block_indicator_activity/example/example_0868/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · CHG_LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0180](../functional_block_indicator_status_power/example/example_0180/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R8 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Module · U1 · DA16200MOD

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Module · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [da16200](../../navigation/functional_block/controller/module/da16200/README.md) / [example_0001](../functional_block_controller_module_da16200/example/example_0001/README.md) | U1 DA16200MOD (unmatched) |

<a name="circuit-6"></a>
### Linear regulator · U7 · XC6222B331MR-G

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [xc6222](../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) / [example_0010](../functional_block_power_supply_linear_regulator_xc6222/example/example_0010/README.md)<br>↳ Output bypass · C1 0.1uF · 3.3V to GND<br>↳ Output bypass · C9 2.2uF · 3.3V to GND | [U7 XC6222B331MR-G](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_torex_xc6222b331mr_g) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) |

<a name="circuit-7"></a>
### Capacitor · 2 × 0.1uF · 2 × 4.7uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1614](../functional_block_analog_capacitor/example/example_1614/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B9 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1614](../functional_block_analog_capacitor/example/example_1614/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B10 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1615](../functional_block_analog_capacitor/example/example_1615/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Capacitor · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0828](../functional_block_analog_capacitor/example/example_0828/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B12 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0831](../functional_block_analog_capacitor/example/example_0831/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-8"></a>
### Diode · D2 · 1A/23V/620mV

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0570](../functional_block_analog_diode/example/example_0570/README.md) | D2 1A/23V/620mV (unmatched) |

<a name="circuit-9"></a>
### Rail bias · 3 × 10k · 2 × 4.7k + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Rail bias · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1891](../functional_block_analog_rail_bias/example/example_1891/README.md) | [R14 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B15 · Rail bias · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0938](../functional_block_analog_rail_bias/example/example_0938/README.md) | [R15 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B16 · Rail bias · R20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1892](../functional_block_analog_rail_bias/example/example_1892/README.md) | [R20 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B17 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1893](../functional_block_analog_rail_bias/example/example_1893/README.md) | [R6 2.0K](https://oom.lt/electronic_resistor_0402_2000_ohm) |
| [B18 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1894](../functional_block_analog_rail_bias/example/example_1894/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B19 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1895](../functional_block_analog_rail_bias/example/example_1895/README.md) | [R7 4.7k](https://oom.lt/electronic_resistor_0402_4700_ohm) |
| [B20 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1896](../functional_block_analog_rail_bias/example/example_1896/README.md) | [R1 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B21 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1897](../functional_block_analog_rail_bias/example/example_1897/README.md) | [R4 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-10"></a>
### Resistor · 2 × 27 · 100 + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1215](../functional_block_analog_resistor/example/example_1215/README.md) | [R18 100](https://oom.lt/electronic_resistor_0402_100_ohm) |
| [B23 · Resistor · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1216](../functional_block_analog_resistor/example/example_1216/README.md) | [R16 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B24 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1217](../functional_block_analog_resistor/example/example_1217/README.md) | [R11 27](https://oom.lt/electronic_resistor_0402_27_ohm) |
| [B25 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1218](../functional_block_analog_resistor/example/example_1218/README.md) | [R12 27](https://oom.lt/electronic_resistor_0402_27_ohm) |

<a name="circuit-11"></a>
### Transistor · Q1 · 20V/4.2A/52mΩ/1.4W

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0310](../functional_block_analog_transistor/example/example_0310/README.md) | Q1 20V/4.2A/52mΩ/1.4W (unmatched) |

<a name="circuit-12"></a>
### Charger · U3 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Charger · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0058](../functional_block_battery_charger/example/example_0058/README.md) | U3 MCP73831 (unmatched) |

<a name="circuit-13"></a>
### Usb uart · U2 · CH340E_MSOP10

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0029](../functional_block_communication_usb_uart_ch340/example/example_0029/README.md) | [U2 CH340E_MSOP10](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e) |

<a name="circuit-14"></a>
### Strap · 4 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-COMBO_2_NC_TRACE + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Strap · MEAS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0988](../functional_block_configuration_strap/example/example_0988/README.md) | MEAS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B30 · Strap · CH_PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0989](../functional_block_configuration_strap/example/example_0989/README.md) | CH_PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B31 · Strap · DA_MEAS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0990](../functional_block_configuration_strap/example/example_0990/README.md) | DA_MEAS0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B32 · Strap · RST0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0991](../functional_block_configuration_strap/example/example_0991/README.md) | RST0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B33 · Strap · SHLD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0992](../functional_block_configuration_strap/example/example_0992/README.md) | SHLD0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B34 · Strap · CHG0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0993](../functional_block_configuration_strap/example/example_0993/README.md) | CHG0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-15"></a>
### JTAG header · J7 · 2 × 5 · 1.27 mm

| Circuit and taxonomy | Components |
|---|---|
| [B35 · JTAG header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2705](../functional_block_connector_header/example/example_2705/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jtag](../../navigation/functional_block/connector/jtag/README.md) / [header](../../navigation/functional_block/connector/jtag/header/README.md) / [1_27_mm](../../navigation/functional_block/connector/jtag/header/1_27_mm/README.md) / [dual_row](../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | J7 CORTEX_JTAG_DEBUG_PTH_NS (unmatched) |

<a name="circuit-16"></a>
### GPIO header · J2 · 28 pads

| Circuit and taxonomy | Components |
|---|---|
| [B36 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [thing_plus](../../navigation/functional_block/connector/header/thing_plus/README.md) / [example_0012](../functional_block_connector_header_thing_plus/example/example_0012/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | J2 THING_PLUS (unmatched) |

<a name="circuit-17"></a>
### Power · JST · J4 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Power · JST · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0114](../functional_block_connector_jst/example/example_0114/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 JST_2MM_MALE (unmatched) |

<a name="circuit-18"></a>
### USB · J5 · USB C

| Circuit and taxonomy | Components |
|---|---|
| [B38 · USB · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0357](../functional_block_connector_usb/example/example_0357/README.md) | J5 USB C (unmatched) |

<a name="circuit-19"></a>
### Switch · MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · SWITCH-SPDT-SMD-AYZ0202

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0686](../functional_block_input_switch/example/example_0686/README.md) | S2 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |
| [B40 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0687](../functional_block_input_switch/example/example_0687/README.md) | [S1 SWITCH-SPDT-SMD-AYZ0202](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-20"></a>
### Reset bias · R13 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Reset bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0161](../functional_block_programming_reset_bias/example/example_0161/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-21"></a>
### Transient suppression · D5 · PRTR5V0U2F

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Transient suppression · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [transient_suppression](../../navigation/functional_block/protection/transient_suppression/README.md) / [example_0102](../functional_block_protection_transient_suppression/example/example_0102/README.md) | D5 PRTR5V0U2F (unmatched) |

<a name="circuit-22"></a>
### Test contacts · 2 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B43 · Test contacts · GPIOC7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1074](../functional_block_test_contact/example/example_1074/README.md) | GPIOC7 TEST-POINT3 (unmatched) |
| [B44 · Test contacts · TMS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1075](../functional_block_test_contact/example/example_1075/README.md) | TMS0 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J7 debug labels share GPIO on U1. Confirm the pin multiplexing. J2 carries wake, power key and a shared reset and SPI clock label.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

44 blocks · 218 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B35) | Debug contacts | TCLK and TMS are named. TDI, TDO and reset positions land on GPIOC8, GPIOC7 and GPIOC6. Check their functions. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B36) | Thing Plus | I²C, U1RXI and U1TXO, A_CH2 and A_CH3 and SPI PICO, POCI and CSB. Check RESET/SPI_CLK. A0 to A3 are open. |
<!-- catalogue-blocks:end -->
