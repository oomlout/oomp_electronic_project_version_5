<!-- pattern-examples:start -->
# SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic) · example_0018

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b8ce7)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7b8ce7 modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md#inside-the-board)

Source · sparkfun · 7b8ce7 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Power and data · JST](../../../../navigation/functional_block/connector/power_and_data/jst/1_25_mm/README.md) | J8 · 4 pads · 1.25 mm | [B1](../../../functional_block_connector_jst/example/example_0105/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle | [B2](../../../functional_block_connector_usb/example/example_0282/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R12 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0223/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · White + 1 more | [B5](../../../functional_block_indicator_activity/example/example_0647/README.md), [B7](../../../functional_block_indicator_activity/example/example_0648/README.md), [B8](../../../functional_block_indicator_activity/example/example_0649/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B6](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Input bypass C1 · Output bypass C2 · Output bypass C5 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0020/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1.0uF | [B10](../../../functional_block_analog_capacitor/example/example_1246/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1247/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 4 × DF5A5.6LFU · 2 × BAT60A + 1 more | [B12](../../../functional_block_analog_diode/example/example_0471/README.md), [B13](../../../functional_block_analog_diode/example/example_0472/README.md), [B14](../../../functional_block_analog_diode/example/example_0473/README.md), [B15](../../../functional_block_analog_diode/example/example_0474/README.md), [B16](../../../functional_block_analog_diode/example/example_0475/README.md), [B17](../../../functional_block_analog_diode/example/example_0476/README.md), [B18](../../../functional_block_analog_diode/example/example_0477/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10 · 100k | [B19](../../../functional_block_analog_rail_bias/example/example_1468/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1469/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 1k | [B21](../../../functional_block_analog_resistor/example/example_0881/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · 6.8mm_ML414H | [B22](../../../functional_block_battery_backup/example/example_0015/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U5 · ZED-X20P | [B23](../../../functional_block_communication_gnss/example/example_0013/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × ~ · RF + 1 more | [B24](../../../functional_block_configuration_strap/example/example_0769/README.md), [B25](../../../functional_block_configuration_strap/example/example_0770/README.md), [B26](../../../functional_block_configuration_strap/example/example_0771/README.md), [B27](../../../functional_block_configuration_strap/example/example_0976/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | SMA_Edge · Val** | [B28](../../../functional_block_connector_coax/example/example_0015/README.md), [B29](../../../functional_block_connector_coax/example/example_0016/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J11 · 6 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2165/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2166/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × 47nH | [B34](../../../functional_block_power_supply_inductor/example/example_0062/README.md), [B35](../../../functional_block_power_supply_inductor/example/example_0063/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 6V/0.5A/1A | [B36](../../../functional_block_programming_reset/example/example_0162/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD0402 · DT1042-04SO<br>Local bypass C13 (inferred) · Local bypass C7 (inferred) | [B37](../../../functional_block_protection_transient_suppression/example/example_0059/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_1172/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1171/README.md), [B38](../../../functional_block_protection_transient_suppression/example/example_0060/README.md), [B39](../../../functional_block_protection_transient_suppression/example/example_0061/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × 1.0mm | [B40](../../../functional_block_test_contact/example/example_0796/README.md), [B41](../../../functional_block_test_contact/example/example_0797/README.md), [B42](../../../functional_block_test_contact/example/example_0798/README.md) |
<!-- pattern-examples:end -->
