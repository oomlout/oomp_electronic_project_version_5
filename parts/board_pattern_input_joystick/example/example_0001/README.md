<!-- pattern-examples:start -->
# Spark Fun Wireless Joy Stick · example_0001

[board_pattern_input_joystick](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c9cc0)

[<img src="../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7c9cc0 modules">](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md#inside-the-board)

Source · sparkfun · 7c9cc0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0132/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U7 · MCP73831<br>Local bypass C6 | [B2](../../../functional_block_battery_charger_mcp73831/example/example_0055/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U6 · MAX1704X<br>Local bypass C5 | [B3](../../../functional_block_battery_fuel_gauge/example/example_0020/README.md) |
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | Q1 · 2.5A/30V | [B4](../../../functional_block_power_supply_load_switch/example/example_0020/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 4.7K | [B5](../../../functional_block_communication_i2c_pullups/example/example_0226/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 2 more | [B6](../../../functional_block_indicator_activity/example/example_0653/README.md), [B7](../../../functional_block_indicator_activity/example/example_0655/README.md), [B9](../../../functional_block_indicator_activity/example/example_0656/README.md), [B10](../../../functional_block_indicator_activity/example/example_0654/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B8](../../../functional_block_indicator_status_power/example/example_0264/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U8 · ATSAMD21G-A | [B11](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0004/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U4 · AP2112K-3.3V<br>Input bypass C1 · Output bypass C2 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0108/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF | [B13](../../../functional_block_analog_capacitor/example/example_1249/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1250/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D6 · 1A/23V/620mV | [B15](../../../functional_block_analog_diode/example/example_0478/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J5 · 2 pads · 2 mm | [B16](../../../functional_block_connector_battery/example/example_0054/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J4 · 4 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1454/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_2366/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2173/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J3 · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2174/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J7 · 2 × 5 · 1.27 mm | [B21](../../../functional_block_connector_header_swd/example/example_0024/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB-ABCONN-11794 | [B22](../../../functional_block_connector_usb/example/example_0284/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/README.md) | U5 · 20 pads | [B23](../../../functional_block_connector_xbee/example/example_0004/README.md) |
| [Joystick](../../../../navigation/functional_block/input/joystick/README.md) | 2 × JOYSTICKPTH | [B24](../../../functional_block_input_joystick/example/example_0011/README.md), [B25](../../../functional_block_input_joystick/example/example_0012/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 4 × SWITCH-MOMENTARY-212MM · 2 × SWITCH-MOMENTARY-2SIDE_EZ | [B26](../../../functional_block_input_switch/example/example_0573/README.md), [B27](../../../functional_block_input_switch/example/example_0487/README.md), [B28](../../../functional_block_input_switch/example/example_0574/README.md), [B29](../../../functional_block_input_switch/example/example_0578/README.md), [B30](../../../functional_block_input_switch/example/example_0575/README.md), [B31](../../../functional_block_input_switch/example/example_0576/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B32](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L1 · FB - 30 Ohm | [B34](../../../functional_block_power_supply_ferrite/example/example_0140/README.md) |
| [Switch](../../../../navigation/functional_block/power_supply/switch/README.md) | S7 · SWITCH_SPDT | [B35](../../../functional_block_power_supply_switch/example/example_0005/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S8 · MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B36](../../../functional_block_programming_reset/example/example_0165/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R13 · 10K | [B37](../../../functional_block_programming_reset_bias/example/example_0125/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3 | [B38](../../../functional_block_test_contact/example/example_0799/README.md), [B39](../../../functional_block_test_contact/example/example_0867/README.md), [B40](../../../functional_block_test_contact/example/example_0741/README.md), [B41](../../../functional_block_test_contact/example/example_0800/README.md) |
<!-- pattern-examples:end -->
