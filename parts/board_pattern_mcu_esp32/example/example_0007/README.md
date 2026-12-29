<!-- pattern-examples:start -->
# ESP32 S2 Thing Plus · example_0007

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16a614)

[<img src="../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="16a614 modules">](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/README.md#inside-the-board)

Source · sparkfun · 16a614 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_s2_thing_plus_esp32_s2_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0027/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B2](../../../functional_block_indicator_activity/example/example_0398/README.md), [B3](../../../functional_block_indicator_activity/example/example_0399/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-S2-WROOM | [B4](../../../functional_block_controller_microcontroller_esp32/example/example_0040/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U3 · AP2112<br>Input bypass C7 · Output bypass C1 · Output bypass C10 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0050/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 15pF · 2 × 4.7uF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0827/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0829/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0830/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0831/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0828/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B11](../../../functional_block_analog_diode/example/example_0352/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 6 × 10k · 2 × 5.1k + 3 more | [B12](../../../functional_block_analog_rail_bias/example/example_0980/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0933/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0934/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0935/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0936/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0937/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0939/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0940/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0941/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0942/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10k · 22k | [B23](../../../functional_block_analog_resistor/example/example_0556/README.md), [B24](../../../functional_block_analog_resistor/example/example_0557/README.md), [B25](../../../functional_block_analog_resistor/example/example_0558/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B26](../../../functional_block_analog_transistor/example/example_0165/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U4 · MCP73831 | [B27](../../../functional_block_battery_charger/example/example_0031/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B28](../../../functional_block_clock_crystal/example/example_0087/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | U2 · CP210X<br>Local bypass C3 (inferred) | [B29](../../../functional_block_communication_usb_uart_cp2102/example/example_0009/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0971/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | GPIO18PU0 · JUMPER-SMT_2_NO_SILK | [B30](../../../functional_block_configuration_address/example/example_0147/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_3_1-NC_TRACE_SILK | [B31](../../../functional_block_configuration_strap/example/example_0509/README.md), [B32](../../../functional_block_configuration_strap/example/example_0510/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J7 · 2 × 4 · 2.54 mm | [B33](../../../functional_block_connector_header/example/example_1484/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J4 · 16 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_1485/README.md) |
| [JTAG header](../../../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | J6 · 2 × 5 · 1.27 mm | [B35](../../../functional_block_connector_header/example/example_1486/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B36](../../../functional_block_connector_jst/example/example_0086/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB-C | [B37](../../../functional_block_connector_usb/example/example_0199/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · 0 | [B38](../../../functional_block_input_switch/example/example_0459/README.md) |
| [Usb switch](../../../../navigation/functional_block/interface/usb_switch/README.md) | U5 · TC7USB40MU | [B39](../../../functional_block_interface_usb_switch/example/example_0001/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B40](../../../functional_block_power_supply_bypass/example/example_1223/README.md) |
| [Boot control](../../../../navigation/functional_block/programming/boot_control/README.md) | Q2 · MBT3904DW1T1 | [B42](../../../functional_block_programming_boot_control/example/example_0002/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B43](../../../functional_block_programming_reset/example/example_0113/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3X4 · TEST-POINTTP_15TH_THRU | [B44](../../../functional_block_test_contact/example/example_0563/README.md), [B45](../../../functional_block_test_contact/example/example_0564/README.md), [B46](../../../functional_block_test_contact/example/example_0565/README.md), [B47](../../../functional_block_test_contact/example/example_0566/README.md), [B48](../../../functional_block_test_contact/example/example_0567/README.md) |
<!-- pattern-examples:end -->
