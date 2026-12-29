# Hardware/ESP32_Thing_Plus_UFL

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

OOMP matched **25 of 34 eligible references (73.5%)**. Those matches cover 17 distinct catalogue entries. The matcher excluded 113 other references. The PCB contains 112 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C6, C19 | 3 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C10 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7`](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g`](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R2, R7, R17, R18 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_33000_ohm`](https://oom.lt/electronic_resistor_0402_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| JP2 | LiPo | JST-2-SMD | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | 0 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | AP2112K-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |
| U5 | ESP-WROOM-32EU | ESP-WROOM-32EU-NARROW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_Thing_Plus_U.FL)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0003](../board_pattern_mcu_esp32/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32 Thing Plus UFL modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0068/README.md) · [SPI](../interface_digital_spi/example/example_0020/README.md) · [UART](../interface_digital_uart/example/example_0030/README.md) · [USB data](../interface_digital_usb/example/example_0021/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0015/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0015/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0043/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0051/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0030/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0049/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0034/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0044/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Charger](#circuit-1) | [Activity](#circuit-2) | [Module](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Diode](#circuit-6) | [Rail bias](#circuit-7) | [Resistor](#circuit-8) | [Transistor](#circuit-9) | [Usb uart](#circuit-10) | [GPIO header](#circuit-11) | [Power · JST](#circuit-12) | [Qwiic](#circuit-13) | [USB](#circuit-14) | [Switch](#circuit-15) | [Boot control](#circuit-16) | [Reset](#circuit-17) | [Test contacts](#circuit-18)

<a name="circuit-1"></a>
### Charger · U1 · MCP73831

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charger · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [example_0064](../functional_block_battery_charger_mcp73831/example/example_0064/README.md) | U1 MCP73831 (unmatched) · [R6 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-2"></a>
### Activity · BLUE · Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0841](../functional_block_indicator_activity/example/example_0841/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0842](../functional_block_indicator_activity/example/example_0842/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Module · U5 · ESP-WROOM-32EU

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Module · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [esp32](../../navigation/functional_block/controller/module/esp32/README.md) / [example_0001](../functional_block_controller_module_esp32/example/example_0001/README.md) | U5 ESP-WROOM-32EU (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U3 · AP2112K-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0073](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0073/README.md)<br>↳ Input bypass · C7 1.0uF · VIN to GND<br>↳ Output bypass · C1 10uF · 3.3V to GND<br>↳ Output bypass · C10 1.0uF · 3.3V to GND | U3 AP2112K-3.3V (unmatched) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · 2 × 4.7uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0831](../functional_block_analog_capacitor/example/example_0831/README.md) | [C19 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B7 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0828](../functional_block_analog_capacitor/example/example_0828/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-6"></a>
### Diode · D2 · 1A/23V/620mV

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0352](../functional_block_analog_diode/example/example_0352/README.md) | D2 1A/23V/620mV (unmatched) |

<a name="circuit-7"></a>
### Rail bias · 3 × 10k · 100k + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0980](../functional_block_analog_rail_bias/example/example_0980/README.md) | [R8 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B10 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0885](../functional_block_analog_rail_bias/example/example_0885/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1848](../functional_block_analog_rail_bias/example/example_1848/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0943](../functional_block_analog_rail_bias/example/example_0943/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0940](../functional_block_analog_rail_bias/example/example_0940/README.md) | [R9 33k](https://oom.lt/electronic_resistor_0402_33000_ohm) |

<a name="circuit-8"></a>
### Resistor · 2 × 10k · 22k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Resistor · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1141](../functional_block_analog_resistor/example/example_1141/README.md) | [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Resistor · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1142](../functional_block_analog_resistor/example/example_1142/README.md) | [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0558](../functional_block_analog_resistor/example/example_0558/README.md) | [R5 22k](https://oom.lt/electronic_resistor_0402_22000_ohm) |

<a name="circuit-9"></a>
### Transistor · Q1 · 2.5A/30V

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0165](../functional_block_analog_transistor/example/example_0165/README.md) | [Q1 2.5A/30V](https://oom.lt/electronic_transistor_sot_23_mosfet_p_channel_enhancement_mode_30_volt_diodes_incorporated_dmg2307l_7) |

<a name="circuit-10"></a>
### Usb uart · U4 · CP210X

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Usb uart · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [example_0006](../functional_block_communication_usb_uart_cp2102/example/example_0006/README.md)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 1.68 mm)<br>↳ Local bypass · C3 4.7uF · 3.3V to GND (inferred, 2.81 mm) | U4 CP210X (unmatched) |
| [B25 · Local bypass for U4 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1223](../functional_block_power_supply_bypass/example/example_1223/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Local bypass for U4 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0971](../functional_block_power_supply_bypass/example/example_0971/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

<a name="circuit-11"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2652](../functional_block_connector_header/example/example_2652/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J2 CONN_12SM_SQ_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B20 · GPIO header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1401](../functional_block_connector_header/example/example_1401/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [J4 CONN_161X16_SM_SQ_NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-12"></a>
### Power · JST · JP2 · 2 pads · 2 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Power · JST · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0086](../functional_block_connector_jst/example/example_0086/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [jst](../../navigation/functional_block/connector/power/jst/README.md) / [2_mm](../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 LiPo (unmatched) |

<a name="circuit-13"></a>
### Qwiic · J3 · QWIIC_CONNECTORJS-1MM

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Qwiic · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [qwiic](../../navigation/functional_block/connector/qwiic/README.md) / [example_0001](../functional_block_connector_qwiic/example/example_0001/README.md) | [J3 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |

<a name="circuit-14"></a>
### USB · J5 · USB_MICRO-B_HALF_PTH_MILL

| Circuit and taxonomy | Components |
|---|---|
| [B23 · USB · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0343](../functional_block_connector_usb/example/example_0343/README.md) | J5 USB_MICRO-B_HALF_PTH_MILL (unmatched) |

<a name="circuit-15"></a>
### Switch · S2 · 0

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0459](../functional_block_input_switch/example/example_0459/README.md) | S2 0 (unmatched) |

<a name="circuit-16"></a>
### Boot control · Q2 · MBT3904DW1T1

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Boot control · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot_control](../../navigation/functional_block/programming/boot_control/README.md) / [example_0004](../functional_block_programming_boot_control/example/example_0004/README.md) | [Q2 MBT3904DW1T1](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) |

<a name="circuit-17"></a>
### Reset · S1 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Reset · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0113](../functional_block_programming_reset/example/example_0113/README.md) | S1 RESET (unmatched) |

<a name="circuit-18"></a>
### Test contacts · TP1 · TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0567](../functional_block_test_contact/example/example_0567/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CP210X drives DTR and RTS into the Q2 boot circuit. J3 shares SCL and SDA with J2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 188 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Thing Plus I/O | SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B20) | Thing Plus SPI | A0 to A5, CHIP_PU, CIPO, COPI and SCK with GPIO16, 17 and 21. |
<!-- catalogue-blocks:end -->
