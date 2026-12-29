<!-- pattern-examples:start -->
# Red VThing Plus · example_0001

[board_pattern_mcu_fe310](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a80b4f)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a80b4f modules">](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md#inside-the-board)

Source · sparkfun · a80b4f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U5 · 32MBit | [B1](../../../functional_block_memory_flash/example/example_0054/README.md) |
| [Debug controller](../../../../navigation/functional_block/programming/debug_controller/README.md) | U4 · MK22FN128VLH10<br>Local bypass C30 (inferred) · Local bypass C7 (inferred) | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_1253/README.md) |
| [USB C](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB Female Type C Connector | [B3](../../../functional_block_connector_usb/example/example_0315/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U1 · MCP73831 | [B4](../../../functional_block_battery_charger_mcp73831/example/example_0062/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B5](../../../functional_block_connector_i2c_qwiic/example/example_0137/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 4.7k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0262/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B7](../../../functional_block_indicator_activity/example/example_0772/README.md), [B8](../../../functional_block_indicator_activity/example/example_0773/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/fe310/README.md) | U6 · FE310 | [B9](../../../functional_block_controller_microcontroller_fe310/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U3 · AP2112-3.3V<br>Input bypass C4 · Output bypass C16 · Output bypass C27 · Output bypass C3 | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0051/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-1.8V | [B11](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0031/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 10uF + 1 more | [B12](../../../functional_block_analog_capacitor/example/example_1409/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1439/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1439/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0979/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1404/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 24V · 1A/23V/620mV | [B17](../../../functional_block_analog_diode/example/example_0383/README.md), [B18](../../../functional_block_analog_diode/example/example_0505/README.md), [B19](../../../functional_block_analog_diode/example/example_0506/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 100 + 1 more | [B20](../../../functional_block_analog_rail_bias/example/example_1669/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1670/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1671/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0943/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 3.1A/30V/105mΩ | [B24](../../../functional_block_analog_transistor/example/example_0272/README.md) |
| [Oscillator](../../../../navigation/functional_block/clock/oscillator/README.md) | Y1 · 32.768KHZ | [B25](../../../functional_block_clock_oscillator/example/example_0009/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y2 · 16MHz | [B26](../../../functional_block_clock_resonator/example/example_0035/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NO_NO-SILK | [B27](../../../functional_block_configuration_strap/example/example_0856/README.md), [B28](../../../functional_block_configuration_strap/example/example_0857/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B29](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J7 · 16 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2478/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | [B31](../../../functional_block_input_switch/example/example_0634/README.md), [B32](../../../functional_block_input_switch/example/example_0635/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C10 · 0.1uF | [B33](../../../functional_block_power_supply_bypass/example/example_1402/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 5 × 0.1uF · 47uF/6.3V | [B34](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1254/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B37](../../../functional_block_power_supply_bypass/example/example_1251/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1251/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1252/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 100k | [B45](../../../functional_block_programming_reset_bias/example/example_0169/README.md) |
| [Test points](../../../../navigation/functional_block/programming/test_points/README.md) | J1 · FEMALE 2x3 | [B46](../../../functional_block_programming_test_points/example/example_0002/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V 0.5A | [B47](../../../functional_block_protection_overcurrent/example/example_0065/README.md) |
<!-- pattern-examples:end -->
