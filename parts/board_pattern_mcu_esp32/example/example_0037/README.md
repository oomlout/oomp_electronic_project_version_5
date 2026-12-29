<!-- pattern-examples:start -->
# Spark Fun Thing Plus ESP32 WROOM C · example_0037

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=feec75)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="feec75 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md#inside-the-board)

Source · sparkfun · feec75 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0393/README.md) |
| [Auto reset](../../../../navigation/functional_block/programming/auto_reset/README.md) | Q2 · MBT3904DW1T1 | [B2](../../../functional_block_programming_auto_reset/example/example_0018/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U1 · MCP73831 | [B3](../../../functional_block_battery_charger/example/example_0066/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0201/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0991/README.md), [B7](../../../functional_block_indicator_activity/example/example_0992/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D12 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0372/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U2 · ESP-WROOM-3232D-NARROW | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0057/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C7 · Output bypass C1 · Output bypass C10 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0159/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U5 · 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0160/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 4.7uF · 0.1uF + 1 more | [B11](../../../functional_block_analog_capacitor/example/example_1024/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1851/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0814/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0828/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · 3A/10V/280mV | [B15](../../../functional_block_analog_diode/example/example_0425/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B16](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_2227/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · 20V/4.2A/52mΩ/1.4W | [B18](../../../functional_block_analog_transistor/example/example_0378/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U4 · MAX17048 | [B19](../../../functional_block_battery_fuel_gauge/example/example_0034/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U7 · CH340C<br>Local bypass C2 (inferred) · Local bypass C4 (inferred) | [B20](../../../functional_block_communication_usb_uart_ch340/example/example_0032/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0999/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP3 · JUMPER-SMT_2_NC_TRACE_SILK | [B21](../../../functional_block_configuration_strap/example/example_1199/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B22](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J5 · 28 pads | [B23](../../../functional_block_connector_header_thing_plus/example/example_0015/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S3 · Boot | [B24](../../../functional_block_input_switch/example/example_0748/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D5 · WS2812 | [B25](../../../functional_block_lighting_addressable_led_ws2812/example/example_0099/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · MICRO-SDFRICTION | [B26](../../../functional_block_memory_removable/example/example_0116/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B28](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S4 · Reset | [B30](../../../functional_block_programming_reset/example/example_0227/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R2 · 10k | [B31](../../../functional_block_programming_reset_bias/example/example_0161/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3X5 | [B32](../../../functional_block_test_contact/example/example_1239/README.md), [B33](../../../functional_block_test_contact/example/example_1240/README.md), [B34](../../../functional_block_test_contact/example/example_1241/README.md), [B35](../../../functional_block_test_contact/example/example_1242/README.md) |
<!-- pattern-examples:end -->
