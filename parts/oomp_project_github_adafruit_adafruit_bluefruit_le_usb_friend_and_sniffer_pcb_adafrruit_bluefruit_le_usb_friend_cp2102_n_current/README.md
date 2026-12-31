# Adafrruit Bluefruit LE USB Friend CP2102N

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafrruit_bluefruit_le_usb_friend_cp2102_n_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 26 eligible references (80.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 35 footprints. The last render placed 16 component models. Check model coverage for U3, LED3, D4, LED4, U1, SW2, X1, SW1, D5, Y1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C8 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C5, C6 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4, D5 | 2 | [`electronic_led_0805_yellow`](https://oom.lt/electronic_led_0805_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED3 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| LED4 | 1 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R7 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| SW1 | 1 | [`electronic_switch_tactile_surface_mount_ck_kmr221nglfs`](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) | KMR2 contact map consistent, probable geometry. Representative family only. | unmatched |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SW2 | EG1213 | EG1390 | No supported OOMP component family could be inferred. |
| U1 | MDBT40 | BLE_MODULE_RAYTAC_MDBT40 | No supported OOMP component family could be inferred. |
| U3 | CP210x | QFN24_4MM_SMSC | No supported OOMP component family could be inferred. |
| X1 | USB-A | USB_A-THM | No supported OOMP component family could be inferred. |
| Y1 | DNC | CRYSTAL_CYL_2X6MM_SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-LE-USB-Friend-and-Sniffer-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafrruit_bluefruit_le_usb_friend_cp2102_n_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [bluetooth](../../navigation/board_pattern/radio/bluetooth/README.md) / [example_0007](../board_pattern_radio_bluetooth/example/example_0007/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafrruit Bluefruit LE USB Friend CP2102 N modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0130/README.md) · [SWD](../interface_programming_swd/example/example_0035/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0186/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0217/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0144/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0216/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0148/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0193/README.md) |

**Still to verify** · CP2102N title versus CP2104 symbol and CP210x value on U3. Verify fitted device.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Linear regulator](#circuit-2) | [Capacitor](#circuit-3) | [Rail bias](#circuit-4) | [Crystal option](#circuit-5) | [Radio](#circuit-6) | [Usb uart](#circuit-7) | [USB](#circuit-8) | [Switch](#circuit-9) | [3.3V rail bypass](#circuit-10) | [Test contacts](#circuit-11)

<a name="circuit-1"></a>
### Activity · 2 × YELLOW · BLUE + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0083](../functional_block_indicator_activity/example/example_0083/README.md) | [LED4 BLUE](https://oom.lt/electronic_led_0805_blue) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0084](../functional_block_indicator_activity/example/example_0084/README.md) | [LED3 RED](https://oom.lt/electronic_led_0805_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0085](../functional_block_indicator_activity/example/example_0085/README.md) | [D4 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0086](../functional_block_indicator_activity/example/example_0086/README.md) | [D5 YELLOW](https://oom.lt/electronic_led_0805_yellow) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0016](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0016/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C6 10uF · 3.3V to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Capacitor · 10uF · 1uF

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0116](../functional_block_analog_capacitor/example/example_0116/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0117](../functional_block_analog_capacitor/example/example_0117/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Rail bias · 3 × 10K · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0186](../functional_block_analog_rail_bias/example/example_0186/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0189](../functional_block_analog_rail_bias/example/example_0189/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0187](../functional_block_analog_rail_bias/example/example_0187/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0188](../functional_block_analog_rail_bias/example/example_0188/README.md) | [R8 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

<a name="circuit-5"></a>
### Crystal option · Y1 · DNC

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal option · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_option](../../navigation/functional_block/clock/crystal_option/README.md) / [example_0001](../functional_block_clock_crystal_option/example/example_0001/README.md) | Y1 DNC (unmatched) |

<a name="circuit-6"></a>
### Radio · U1 · MDBT40

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [mdbt40](../../navigation/functional_block/communication/radio/mdbt40/README.md) / [example_0002](../functional_block_communication_radio_mdbt40/example/example_0002/README.md)<br>↳ Local bypass · C1 1uF · 3.3V to GND (inferred, 2.29 mm) | U1 MDBT40 (unmatched) |
| [B19 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0288](../functional_block_power_supply_bypass/example/example_0288/README.md) | [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-7"></a>
### Usb uart · U3 · CP210x

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Usb uart · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp210x](../../navigation/functional_block/communication/usb_uart/cp210x/README.md) / [example_0001](../functional_block_communication_usb_uart_cp210x/example/example_0001/README.md) | U3 CP210x (unmatched) |

<a name="circuit-8"></a>
### USB · X1 · USB-A

| Circuit and taxonomy | Components |
|---|---|
| [B15 · USB · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0037](../functional_block_connector_usb/example/example_0037/README.md) | X1 USB-A (unmatched) |

<a name="circuit-9"></a>
### Switch · EG1213 · KMR2

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0125](../functional_block_input_switch/example/example_0125/README.md) | SW2 EG1213 (unmatched) |
| [B17 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0126](../functional_block_input_switch/example/example_0126/README.md) | [SW1 KMR2](https://oom.lt/electronic_switch_tactile_surface_mount_ck_kmr221nglfs) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 10uF · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B18 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0287](../functional_block_power_supply_bypass/example/example_0287/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · 3.3V rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0289](../functional_block_power_supply_bypass/example/example_0289/README.md) | [C8 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-11"></a>
### Test contacts · 4 × TESTPOINTROUND2MM

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0101](../functional_block_test_contact/example/example_0101/README.md) | TP1 TESTPOINTROUND2MM (unmatched) |
| [B22 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0102](../functional_block_test_contact/example/example_0102/README.md) | TP2 TESTPOINTROUND2MM (unmatched) |
| [B23 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0103](../functional_block_test_contact/example/example_0103/README.md) | TP3 TESTPOINTROUND2MM (unmatched) |
| [B24 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b9910&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0104](../functional_block_test_contact/example/example_0104/README.md) | TP4 TESTPOINTROUND2MM (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Bridge TXD and RTS reach RXD and CTS on the module side. Y1 is marked DNC. The CP210x value and CP2104 symbol do not settle the CP2102N suffix.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 130 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

CP2102N title versus CP2104 symbol and CP210x value on U3. Verify fitted device.
<!-- catalogue-blocks:end -->
