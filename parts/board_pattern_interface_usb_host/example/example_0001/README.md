<!-- pattern-examples:start -->
# USB C Host Shield · example_0001

[board_pattern_interface_usb_host](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b037fb)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b037fb modules">](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/README.md#inside-the-board)

Source · sparkfun · b037fb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_usb_c_host_shield_usb_c_host_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Usb host](../../../../navigation/functional_block/communication/usb_host/max3421/README.md) | U5 · MAX3421<br>Local bypass C4 (inferred) | [B1](../../../functional_block_communication_usb_host_max3421/example/example_0001/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B2](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · LM1117 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0101/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) | U6 · 3.3V/150mA<br>Output bypass C8 | [B4](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0010/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 10uF + 1 more | [B5](../../../functional_block_analog_capacitor/example/example_1447/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1449/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1450/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1451/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1452/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1448/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 56k · 10k + 2 more | [B11](../../../functional_block_analog_rail_bias/example/example_1695/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1696/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1697/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1698/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1699/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R8 · 240 | [B16](../../../functional_block_analog_resistor/example/example_1017/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12.0mhZ | [B17](../../../functional_block_clock_crystal/example/example_0164/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SHLD0 · JUMPER-SMT_2_NC_TRACE_SILK | [B18](../../../functional_block_configuration_strap/example/example_0863/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 · 32 pads · 2.54 mm | [B19](../../../functional_block_connector_arduino/example/example_0052/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2493/README.md), [B21](../../../functional_block_connector_header/example/example_2494/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB-C | [B22](../../../functional_block_connector_usb/example/example_0320/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · Main Power + 1 more | [B23](../../../functional_block_input_switch/example/example_0640/README.md), [B24](../../../functional_block_input_switch/example/example_0641/README.md), [B25](../../../functional_block_input_switch/example/example_0642/README.md) |
| [74hc4050](../../../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) | U3 · 74HC4050 | [B26](../../../functional_block_level_translation_integrated_74hc4050/example/example_0039/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B27](../../../functional_block_power_supply_bypass/example/example_1242/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1302/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B29](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R4 · 10k | [B31](../../../functional_block_programming_reset_bias/example/example_0147/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 6V/0.75A | [B32](../../../functional_block_protection_overcurrent/example/example_0066/README.md) |
<!-- pattern-examples:end -->
