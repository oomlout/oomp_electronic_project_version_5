# Hardware/ESP32_LoRa_1_Channel_Gateway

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

OOMP matched **25 of 31 eligible references (80.6%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 85 other references. The PCB contains 87 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C7 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1`](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g`](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R4, R5, R7, R8 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R9 | 2 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| J6 | QWIIC | 1X04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | 0 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U2 | ESP-WROOM-32NARROW | ESP-WROOM-32-NARROW | No supported OOMP component family could be inferred. |
| U4 | RFM95W | RFM95_96_97_98W | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_LoRa_1Ch_Gateway)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_lo_ra_1_ch_gateway_esp32_lo_ra_1_channel_gateway_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [lora](../../navigation/board_pattern/radio/lora/README.md) / [example_0001](../board_pattern_radio_lora/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32 Lo Ra 1 Channel Gateway modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0506/README.md) · [SPI](../interface_digital_spi/example/example_0221/README.md) · [UART](../interface_digital_uart/example/example_0262/README.md) · [USB data](../interface_digital_usb/example/example_0179/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0119/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0235/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0138/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0400/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0446/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0303/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0392/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0183/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0157/README.md) |

[Boot](#circuit-1) | [Qwiic · I²C](#circuit-2) | [Activity](#circuit-3) | [Indicator](#circuit-4) | [Pullups · I²C](#circuit-5) | [Module](#circuit-6) | [Linear regulator](#circuit-7) | [Capacitor](#circuit-8) | [Radio](#circuit-9) | [Usb uart](#circuit-10) | [Strap](#circuit-11) | [Antenna](#circuit-12) | [Radio antenna feed header](#circuit-13) | [SPI header](#circuit-14) | [USB](#circuit-15) | [3.3V rail bypass](#circuit-16) | [Reset bias](#circuit-17)

<a name="circuit-1"></a>
### Boot · Q1 · MBT3904DW1T1

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boot · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0026](../functional_block_programming_boot/example/example_0026/README.md) | [Q1 MBT3904DW1T1](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) · [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · S1 RESET (unmatched) · S2 0 (unmatched) |

<a name="circuit-2"></a>
### Qwiic · I²C · J6 · QWIIC

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Qwiic · I²C · J6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0110](../functional_block_connector_i2c_qwiic/example/example_0110/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J6 QWIIC (unmatched) · [J5 CONN_10NO_SILK_PTH_FEMALE](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-3"></a>
### Activity · D2 · BLUE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0652](../functional_block_indicator_activity/example/example_0652/README.md) | [D2 BLUE](https://oom.lt/electronic_led_0603_blue) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0311](../functional_block_indicator_status_power/example/example_0311/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-5"></a>
### Pullups · I²C · R6 · 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Pullups · I²C · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0225](../functional_block_communication_i2c_pullups/example/example_0225/README.md) | [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R9 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-6"></a>
### Module · U2 · ESP-WROOM-32NARROW

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Module · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [esp32](../../navigation/functional_block/controller/module/esp32/README.md) / [example_0003](../functional_block_controller_module_esp32/example/example_0003/README.md) | U2 ESP-WROOM-32NARROW (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U1 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0107](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0107/README.md)<br>↳ Output bypass · C4 1.0uF · 3.3V to GND | [U1 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Capacitor · C1 · 1.0uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1248](../functional_block_analog_capacitor/example/example_1248/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-9"></a>
### Radio · U4 · RFM95W

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Radio · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rfm95w](../../navigation/functional_block/communication/radio/rfm95w/README.md) / [example_0001](../functional_block_communication_radio_rfm95w/example/example_0001/README.md) | U4 RFM95W (unmatched) |

<a name="circuit-10"></a>
### Usb uart · U3 · CH340C

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Usb uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0023](../functional_block_communication_usb_uart_ch340/example/example_0023/README.md) | [U3 CH340C](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) |

<a name="circuit-11"></a>
### Strap · JP1 · Ant Sel

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0773](../functional_block_configuration_strap/example/example_0773/README.md) | JP1 Ant Sel (unmatched) |

<a name="circuit-12"></a>
### Antenna · J2 · U.FL

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Antenna · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [antenna](../../navigation/functional_block/connector/antenna/README.md) / [example_0016](../functional_block_connector_antenna/example/example_0016/README.md) | [J2 U.FL](https://oom.lt/electronic_connector_u_fl_surface_mount_i_pex_u_fl_r_smt_1) |

<a name="circuit-13"></a>
### Radio antenna feed header · J3 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Radio antenna feed header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2171](../functional_block_connector_header/example/example_2171/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [J3 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-14"></a>
### SPI header · J4 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · SPI header · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2172](../functional_block_connector_header/example/example_2172/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J4 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-15"></a>
### USB · J1 · USB

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0283](../functional_block_connector_usb/example/example_0283/README.md) | J1 USB (unmatched) |

<a name="circuit-16"></a>
### 3.3V rail bypass · 2 × 0.1uF · 10uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B16 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B18 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B19 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1173](../functional_block_power_supply_bypass/example/example_1173/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-17"></a>
### Reset bias · R4 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Reset bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c83a9&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0124](../functional_block_programming_reset_bias/example/example_0124/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J4 shares the radio SPI bus. J5 takes serial and I2C, shared with J6. J3 is on ANT and JP1 links the U.FL port. RFM_RST has its own bias. CH340C drives DTR and RTS.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

20 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B2) | I²C access + UART serial | Exposes GND, IO4, IO5, IO18, IO19, IO23, RXI and more · connects to U2 ESP-WROOM-32NARROW / U3 CH340C |
| [J3](oomp_normalized/presentation/functional_blocks.html#B13) | Radio antenna feed | ANT reaches the RFM95W module. JP1 links the separate U.FL jack. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B14) | SPI access | Access the synchronous serial bus · Exposes 3.3V, GND, IO25, IO27, MISO, MOSI, RESET and more · connects to U2 ESP-WROOM-32NARROW / U4 RFM95W |
<!-- catalogue-blocks:end -->
