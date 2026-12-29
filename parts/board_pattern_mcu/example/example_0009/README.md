<!-- pattern-examples:start -->
# Spark Fun Thing Plus NINA B306 · example_0009

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39c3ab)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/presentation/module_square.svg" width="540" alt="39c3ab modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md#inside-the-board)

Source · sparkfun · 39c3ab · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB-C | [B1](../../../functional_block_connector_usb/example/example_0227/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U4 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0036/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J6 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0057/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0154/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0471/README.md), [B7](../../../functional_block_indicator_activity/example/example_0472/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0202/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/nina_b306/README.md) | U2 · U-BLOX_NINA_B306<br>Local bypass C2 (inferred) · Local bypass C3 (inferred) | [B8](../../../functional_block_controller_module_nina_b306/example/example_0001/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) | U3 · XC6222B331MR-G<br>Input bypass C6 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0005/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U7 · BME280<br>Local bypass C13 · Local bypass C16 | [B10](../../../functional_block_sensor_environmental_bme280/example/example_0011/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/ism330/README.md) | U6 · ISM330DHCX<br>Local bypass C12 · Local bypass C15 | [B11](../../../functional_block_sensor_motion_ism330/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 1.0nF + 1 more | [B12](../../../functional_block_analog_capacitor/example/example_0948/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1635/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0949/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0950/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0828/README.md), [B17](../../../functional_block_analog_capacitor/example/example_0831/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 3A/10V/280mV | [B18](../../../functional_block_analog_diode/example/example_0384/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10k | [B19](../../../functional_block_analog_rail_bias/example/example_1113/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1114/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1115/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R16 · 10k | [B21](../../../functional_block_configuration_address_bias/example/example_0050/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 20V/4.2A/52mΩ/1.4W | [B24](../../../functional_block_analog_transistor/example/example_0195/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U5 · MAX17048 | [B25](../../../functional_block_battery_fuel_gauge/example/example_0016/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-COMBO_2_NC_TRACE · JUMPER-SMT_2_NC_TRACE_SILK | [B26](../../../functional_block_configuration_strap/example/example_0590/README.md), [B27](../../../functional_block_configuration_strap/example/example_1046/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J5 · 2 pads · 2 mm | [B28](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/README.md) | J3 · 5 pads | [B29](../../../functional_block_connector_header_swd/example/example_0018/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J2 · 28 pads | [B30](../../../functional_block_connector_header_thing_plus/example/example_0003/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D1 · WS2812 | [B31](../../../functional_block_lighting_addressable_led_ws2812/example/example_0082/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J4 · MICRO-SDFRICTION | [B32](../../../functional_block_memory_removable/example/example_0067/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B35](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0999/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 120Ω | [B37](../../../functional_block_power_supply_ferrite/example/example_0133/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B38](../../../functional_block_programming_reset/example/example_0227/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U1 · ESD Diode | [B39](../../../functional_block_protection_transient_suppression/example/example_0044/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 7 × TEST-POINT3X5 | [B40](../../../functional_block_test_contact/example/example_0654/README.md), [B41](../../../functional_block_test_contact/example/example_0655/README.md), [B42](../../../functional_block_test_contact/example/example_0656/README.md), [B43](../../../functional_block_test_contact/example/example_0657/README.md), [B44](../../../functional_block_test_contact/example/example_0658/README.md), [B45](../../../functional_block_test_contact/example/example_0659/README.md), [B46](../../../functional_block_test_contact/example/example_0660/README.md) |
<!-- pattern-examples:end -->
