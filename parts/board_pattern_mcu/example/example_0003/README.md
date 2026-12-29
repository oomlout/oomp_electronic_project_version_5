<!-- pattern-examples:start -->
# Spark Fun Azure Wave Module Thing Plus AW CU488 · example_0003

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=113898)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/presentation/module_square.svg" width="540" alt="113898 modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/README.md#inside-the-board)

Source · sparkfun · 113898 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_aw_cu488_spark_fun_azure_wave_module_thing_plus_aw_cu488_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0019/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B2](../../../functional_block_indicator_activity/example/example_0375/README.md), [B4](../../../functional_block_indicator_activity/example/example_0376/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0165/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/aw_cu488/README.md) | U1 · AW-CU488<br>Local bypass C4 (inferred) | [B5](../../../functional_block_controller_module_aw_cu488/example/example_0001/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1020/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) | U3 · XC6222B331MR-G<br>Input bypass C7 · Output bypass C1 · Output bypass C10 | [B6](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 4.7uF | [B7](../../../functional_block_analog_capacitor/example/example_0831/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0828/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B9](../../../functional_block_analog_diode/example/example_0352/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 2 × 5.1k + 4 more | [B10](../../../functional_block_analog_rail_bias/example/example_0980/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0889/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0890/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0891/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0892/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0893/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0941/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0942/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10k · 100 + 1 more | [B19](../../../functional_block_analog_resistor/example/example_0480/README.md), [B20](../../../functional_block_analog_resistor/example/example_0481/README.md), [B21](../../../functional_block_analog_resistor/example/example_0482/README.md), [B22](../../../functional_block_analog_resistor/example/example_0483/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 3.1A/30V/105mΩ | [B23](../../../functional_block_analog_transistor/example/example_0161/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U4 · MCP73831 | [B24](../../../functional_block_battery_charger/example/example_0030/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | U2 · CP210X<br>Local bypass C2 (inferred) · Local bypass C3 (inferred) | [B25](../../../functional_block_communication_usb_uart_cp2102/example/example_0007/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1223/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0971/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_3_1-NC_TRACE_SILK | [B26](../../../functional_block_configuration_strap/example/example_0490/README.md), [B27](../../../functional_block_configuration_strap/example/example_0491/README.md), [B28](../../../functional_block_configuration_strap/example/example_0492/README.md), [B29](../../../functional_block_configuration_strap/example/example_0493/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 5 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_1405/README.md), [B31](../../../functional_block_connector_header/example/example_1406/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J1 · 28 pads | [B32](../../../functional_block_connector_header_thing_plus/example/example_0002/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J2 · 2 pads · 2 mm | [B33](../../../functional_block_connector_jst/example/example_0086/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB-C | [B34](../../../functional_block_connector_usb/example/example_0193/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · SW2/BOOT | [B35](../../../functional_block_input_switch/example/example_0454/README.md) |
| [Boot control](../../../../navigation/functional_block/programming/boot_control/README.md) | Q2 · MBT3904DW1T1 | [B39](../../../functional_block_programming_boot_control/example/example_0001/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · SW1/RESET | [B40](../../../functional_block_programming_reset/example/example_0108/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D6 · PRTR5V0U2F | [B41](../../../functional_block_protection_transient_suppression/example/example_0024/README.md) |
<!-- pattern-examples:end -->
