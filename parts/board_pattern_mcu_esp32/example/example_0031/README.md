<!-- pattern-examples:start -->
# SparkFun Thing Plus - ESP32-S3 · example_0031

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bdaea9)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bdaea9 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/README.md#inside-the-board)

Source · sparkfun · bdaea9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_s3_spark_fun_thing_plus_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle | [B1](../../../functional_block_connector_usb/example/example_0334/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U5 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0053/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0155/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Green · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0825/README.md), [B6](../../../functional_block_indicator_activity/example/example_0826/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D5 · Red | [B5](../../../functional_block_indicator_status_power/example/example_0316/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R12 · 2.2k | [B7](../../../functional_block_communication_i2c_pullups/example/example_0291/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U3 · ESP32-S3-MINI | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0053/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U1 · RT9080-3.3<br>Input bypass C14 · Output bypass C3 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0026/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U6 · RT9080-3.3<br>Input bypass C10 · Output bypass C13 | [B10](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0027/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1.0uF + 1 more | [B11](../../../functional_block_analog_capacitor/example/example_1501/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1502/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1503/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × BAT60A | [B14](../../../functional_block_analog_diode/example/example_0531/README.md), [B15](../../../functional_block_analog_diode/example/example_0532/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 7 × 10k · 2 × 100k | [B16](../../../functional_block_analog_rail_bias/example/example_1799/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1800/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1801/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1802/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1803/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1804/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1805/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1806/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1807/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R17 · 10k | [B25](../../../functional_block_analog_resistor/example/example_1108/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U4 · MAX17048 | [B26](../../../functional_block_battery_fuel_gauge/example/example_0026/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP2 · ~ | [B27](../../../functional_block_configuration_strap/example/example_0924/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B28](../../../functional_block_connector_battery/example/example_0072/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | U10 · 28 pads | [B29](../../../functional_block_connector_header_thing_plus/example/example_0008/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × SMD_4.6x2.8mm_h2.5mm | [B30](../../../functional_block_input_switch/example/example_0667/README.md), [B31](../../../functional_block_input_switch/example/example_0668/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D6 · WS2812B | [B32](../../../functional_block_lighting_addressable_led_ws2812/example/example_0094/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · microSD_Friction | [B33](../../../functional_block_memory_removable/example/example_0093/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 22uF + 1 more | [B34](../../../functional_block_power_supply_bypass/example/example_1293/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1296/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1297/README.md) |
| [3.3V_P rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B35](../../../functional_block_power_supply_bypass/example/example_1294/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1294/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1295/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 4.7uF | [B40](../../../functional_block_power_supply_bypass/example/example_1298/README.md) |
| [Esd](../../../../navigation/functional_block/protection/esd/README.md) | U2 · DT1042-04SO | [B41](../../../functional_block_protection_esd/example/example_0020/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × 1.0mm | [B42](../../../functional_block_test_contact/example/example_1011/README.md), [B43](../../../functional_block_test_contact/example/example_1012/README.md) |
<!-- pattern-examples:end -->
