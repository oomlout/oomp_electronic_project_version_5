<!-- pattern-examples:start -->
# Spark Fun Thing Plus NORA W306 · example_0023

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fc9a1c)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/oomp_normalized/presentation/module_square.svg" width="540" alt="fc9a1c modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/README.md#inside-the-board)

Source · sparkfun · fc9a1c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nora_w306_spark_fun_thing_plus_nora_w306_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB-C | [B1](../../../functional_block_connector_usb/example/example_0390/README.md) |
| [Auto reset](../../../../navigation/functional_block/programming/auto_reset/README.md) | Q2 · MBT3904DW1T1 | [B2](../../../functional_block_programming_auto_reset/example/example_0017/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0200/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R28 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0345/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0972/README.md), [B7](../../../functional_block_indicator_activity/example/example_0973/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B6](../../../functional_block_indicator_status_power/example/example_0368/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/nora_w306/README.md) | U1 · UBLOX_NORA_W306<br>Local bypass C4 | [B8](../../../functional_block_controller_module_nora_w306/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) | U3 · XC6222B331MR-G<br>Input bypass C7 · Output bypass C1 · Output bypass C10 | [B9](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 0.1uF · 3 × 4.7uF + 1 more | [B10](../../../functional_block_analog_capacitor/example/example_1807/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1024/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1808/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1809/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1810/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0814/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1811/README.md), [B17](../../../functional_block_analog_capacitor/example/example_0813/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B18](../../../functional_block_analog_diode/example/example_0608/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 100k · 2 × 1k + 3 more | [B19](../../../functional_block_analog_rail_bias/example/example_2175/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_2176/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1082/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0980/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_2177/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_2178/README.md), [B25](../../../functional_block_analog_rail_bias/example/example_2179/README.md), [B26](../../../functional_block_analog_rail_bias/example/example_2180/README.md), [B27](../../../functional_block_analog_rail_bias/example/example_2181/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 100 · 100k + 2 more | [B28](../../../functional_block_analog_resistor/example/example_1215/README.md), [B29](../../../functional_block_analog_resistor/example/example_1390/README.md), [B30](../../../functional_block_analog_resistor/example/example_1391/README.md), [B31](../../../functional_block_analog_resistor/example/example_1392/README.md), [B32](../../../functional_block_analog_resistor/example/example_1393/README.md), [B33](../../../functional_block_analog_resistor/example/example_1394/README.md), [B34](../../../functional_block_analog_resistor/example/example_1395/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 3 × 20V/4.2A/52mΩ/1.4W · 20V/0.2A/8MHz/1.2Ω/1Vth | [B35](../../../functional_block_analog_transistor/example/example_0373/README.md), [B36](../../../functional_block_analog_transistor/example/example_0374/README.md), [B37](../../../functional_block_analog_transistor/example/example_0375/README.md), [B38](../../../functional_block_analog_transistor/example/example_0376/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U4 · MCP73831 | [B39](../../../functional_block_battery_charger/example/example_0030/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U5 · MAX17048 | [B40](../../../functional_block_battery_fuel_gauge/example/example_0032/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2102/README.md) | U6 · CP2102N | [B41](../../../functional_block_communication_usb_uart_cp2102/example/example_0014/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × JUMPER-SMT_2_NC_TRACE_SILK · 2 × JUMPER-SMT_3_1-NC_TRACE_SILK + 1 more | [B42](../../../functional_block_configuration_strap/example/example_1190/README.md), [B43](../../../functional_block_configuration_strap/example/example_1191/README.md), [B44](../../../functional_block_configuration_strap/example/example_1192/README.md), [B45](../../../functional_block_configuration_strap/example/example_0492/README.md), [B46](../../../functional_block_configuration_strap/example/example_1193/README.md), [B47](../../../functional_block_configuration_strap/example/example_1194/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J2 · 2 pads · 2 mm | [B48](../../../functional_block_connector_battery/example/example_0079/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J6 · 2 × 5 · 1.27 mm | [B49](../../../functional_block_connector_header_swd/example/example_0048/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/README.md) | J1 · 28 pads | [B50](../../../functional_block_connector_header_thing_plus/example/example_0014/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | BOOT · USER | [B51](../../../functional_block_input_switch/example/example_0740/README.md), [B52](../../../functional_block_input_switch/example/example_0741/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | D5 · WS2812 | [B53](../../../functional_block_lighting_addressable_led_ws2812/example/example_0098/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J4 · SDFRICTION | [B54](../../../functional_block_memory_removable/example/example_0113/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B55](../../../functional_block_programming_reset/example/example_0225/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D6 · PRTR5V0U2F | [B56](../../../functional_block_protection_transient_suppression/example/example_0118/README.md) |
<!-- pattern-examples:end -->
