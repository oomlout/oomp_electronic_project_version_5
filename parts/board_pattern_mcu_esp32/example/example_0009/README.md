<!-- pattern-examples:start -->
# Qwiic Pocket Dev ESP32 C6 · example_0009

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=341865)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/presentation/module_square.svg" width="540" alt="341865 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/README.md#inside-the-board)

Source · sparkfun · 341865 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pocket_dev_board_esp32_c6_qwiic_pocket_dev_esp32_c6_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB](../../../../navigation/functional_block/communication/usb/cc_pulldown/README.md) | R6 · 5.1k | [B1](../../../functional_block_communication_usb_cc_pulldown/example/example_0020/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831 | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0041/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Yellow · BLUE | [B3](../../../functional_block_indicator_activity/example/example_0466/README.md), [B10](../../../functional_block_indicator_activity/example/example_0467/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R13 · 1M | [B4](../../../functional_block_battery_voltage_sense/example/example_0012/README.md) |
| [Boot](../../../../navigation/functional_block/programming/boot/README.md) | BOOT0 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B5](../../../functional_block_programming_boot/example/example_0022/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | RESET0 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B6](../../../functional_block_programming_reset/example/example_0127/README.md) |
| [Source selection](../../../../navigation/functional_block/power_supply/source_selection/README.md) | Q1 · 20V/4.2A/52mΩ/1.4W | [B7](../../../functional_block_power_supply_source_selection/example/example_0005/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B8](../../../functional_block_connector_i2c_qwiic/example/example_0052/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 2.2k | [B9](../../../functional_block_communication_i2c_pullups/example/example_0148/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · LED-RED_0603-KB | [B11](../../../functional_block_indicator_status_power/example/example_0197/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-C6-MINI-1 | [B12](../../../functional_block_controller_microcontroller_esp32/example/example_0043/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-33GJ5<br>Input bypass C1 | [B13](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0012/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R7 · 100k | [B14](../../../functional_block_analog_rail_bias/example/example_1082/README.md) |
| [Enable bias](../../../../navigation/functional_block/configuration/enable_bias/README.md) | R8 · 100k | [B15](../../../functional_block_configuration_enable_bias/example/example_0007/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | R12 · 100k | [B16](../../../functional_block_configuration_pullup/example/example_0030/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SHLD0 · JUMPER-SMT_2_NC_TRACE_SILK | [B17](../../../functional_block_configuration_strap/example/example_0575/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J5 · 2 pads · 2 mm | [B18](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1641/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J3 · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_1642/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB Female Type C Connector | [B21](../../../functional_block_connector_usb/example/example_0220/README.md) |
| [V_USB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 2.2uF | [B22](../../../functional_block_power_supply_bypass/example/example_1014/README.md) |
| [V_BATT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 2.2uF | [B23](../../../functional_block_power_supply_bypass/example/example_1015/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3 | [B24](../../../functional_block_test_contact/example/example_0645/README.md), [B25](../../../functional_block_test_contact/example/example_0646/README.md), [B26](../../../functional_block_test_contact/example/example_0647/README.md), [B27](../../../functional_block_test_contact/example/example_0725/README.md) |
<!-- pattern-examples:end -->
