<!-- pattern-examples:start -->
# ESP32 Thing Plus UFL · example_0003

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce)

[<img src="../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0fbcce modules">](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md#inside-the-board)

Source · sparkfun · 0fbcce · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0064/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B2](../../../functional_block_indicator_activity/example/example_0841/README.md), [B3](../../../functional_block_indicator_activity/example/example_0842/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/esp32/README.md) | U5 · ESP-WROOM-32EU | [B4](../../../functional_block_controller_module_esp32/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3V<br>Input bypass C7 · Output bypass C1 · Output bypass C10 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0073/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 4.7uF | [B6](../../../functional_block_analog_capacitor/example/example_0831/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0828/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B8](../../../functional_block_analog_diode/example/example_0352/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 100k + 1 more | [B9](../../../functional_block_analog_rail_bias/example/example_0980/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0885/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1848/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0943/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0940/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10k · 22k | [B14](../../../functional_block_analog_resistor/example/example_1141/README.md), [B15](../../../functional_block_analog_resistor/example/example_1142/README.md), [B16](../../../functional_block_analog_resistor/example/example_0558/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B17](../../../functional_block_analog_transistor/example/example_0165/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | U4 · CP210X<br>Local bypass C2 (inferred) · Local bypass C3 (inferred) | [B18](../../../functional_block_communication_usb_uart_cp2102/example/example_0006/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1223/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0971/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2652/README.md), [B20](../../../functional_block_connector_header/example/example_1401/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B21](../../../functional_block_connector_jst/example/example_0086/README.md) |
| [Qwiic](../../../../navigation/functional_block/connector/qwiic/README.md) | J3 · QWIIC_CONNECTORJS-1MM | [B22](../../../functional_block_connector_qwiic/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB_MICRO-B_HALF_PTH_MILL | [B23](../../../functional_block_connector_usb/example/example_0343/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · 0 | [B24](../../../functional_block_input_switch/example/example_0459/README.md) |
| [Boot control](../../../../navigation/functional_block/programming/boot_control/README.md) | Q2 · MBT3904DW1T1 | [B27](../../../functional_block_programming_boot_control/example/example_0004/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B28](../../../functional_block_programming_reset/example/example_0113/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINTTP_15TH_THRU | [B29](../../../functional_block_test_contact/example/example_0567/README.md) |
<!-- pattern-examples:end -->
