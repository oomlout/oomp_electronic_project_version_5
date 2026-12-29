<!-- pattern-examples:start -->
# SparkFun Thing Plus - ESP32-C5 · example_0020

[board_pattern_mcu_esp32](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69d444)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/presentation/module_square.svg" width="540" alt="69d444 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/README.md#inside-the-board)

Source · sparkfun · 69d444 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_c5_spark_fun_thing_plus_esp32_c5_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_C_Receptacle | [B1](../../../functional_block_connector_usb/example/example_0269/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U5 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0043/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0097/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | 2 × Red | [B4](../../../functional_block_indicator_status_power/example/example_0243/README.md), [B5](../../../functional_block_indicator_status_power/example/example_0244/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D6 · Yellow | [B6](../../../functional_block_indicator_activity/example/example_0594/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | U1 · ESP32-C5-WROOM-1 | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0046/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Input bypass C2 · Output bypass C3 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0017/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U4 · RT9080-3.3<br>Input bypass C4 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0018/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2.2uF | [B10](../../../functional_block_analog_capacitor/example/example_1178/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1179/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1180/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · DT1042-04SO | [B13](../../../functional_block_analog_diode/example/example_0428/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 6 × 100k | [B14](../../../functional_block_analog_rail_bias/example/example_1376/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1377/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1378/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1379/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1380/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1381/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 2.2k | [B20](../../../functional_block_analog_resistor/example/example_0823/README.md), [B21](../../../functional_block_analog_resistor/example/example_0824/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U6 · MAX17048 | [B22](../../../functional_block_battery_fuel_gauge/example/example_0019/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | DO · I2C + 8 more | [B23](../../../functional_block_configuration_strap/example/example_0715/README.md), [B24](../../../functional_block_configuration_strap/example/example_0716/README.md), [B25](../../../functional_block_configuration_strap/example/example_0717/README.md), [B26](../../../functional_block_configuration_strap/example/example_0718/README.md), [B27](../../../functional_block_configuration_strap/example/example_0719/README.md), [B28](../../../functional_block_configuration_strap/example/example_0720/README.md), [B29](../../../functional_block_configuration_strap/example/example_0721/README.md), [B30](../../../functional_block_configuration_strap/example/example_0722/README.md), [B31](../../../functional_block_configuration_strap/example/example_0723/README.md), [B32](../../../functional_block_configuration_strap/example/example_0724/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B33](../../../functional_block_connector_battery/example/example_0058/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | U3 · 28 pads | [B34](../../../functional_block_connector_header_thing_plus/example/example_0004/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × SMD_4.6x2.8mm_h2.5mm | [B35](../../../functional_block_input_switch/example/example_0545/README.md), [B36](../../../functional_block_input_switch/example/example_0546/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D2 · WS2812B | [B37](../../../functional_block_lighting_addressable_led_ws2812/example/example_0084/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J4 · microSD_Friction | [B38](../../../functional_block_memory_removable/example/example_0079/README.md) |
| [3.3V_P rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 2.2uF | [B39](../../../functional_block_power_supply_bypass/example/example_1023/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1129/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 2.2uF | [B40](../../../functional_block_power_supply_bypass/example/example_1128/README.md) |
| [Polarity](../../../../navigation/functional_block/protection/polarity/README.md) | U7 · LM66200 | [B42](../../../functional_block_protection_polarity/example/example_0001/README.md) |
<!-- pattern-examples:end -->
