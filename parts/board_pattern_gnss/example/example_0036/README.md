<!-- pattern-examples:start -->
# SparkFun Quadband GNSS RTK with Heading Breakout - LG580P (Qwiic) · example_0036

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d81fcc)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d81fcc modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/README.md#inside-the-board)

Source · sparkfun · d81fcc · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_lg580_p_spark_fun_gnss_lg580_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Data only · JST](../../../../navigation/functional_block/connector/data/jst/1_25_mm/README.md) | J8 · 4 pads · 1.25 mm | [B1](../../../functional_block_connector_jst/example/example_0132/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle | [B2](../../../functional_block_connector_usb/example/example_0361/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0128/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · Green + 2 more | [B4](../../../functional_block_indicator_activity/example/example_0886/README.md), [B5](../../../functional_block_indicator_activity/example/example_0887/README.md), [B7](../../../functional_block_indicator_activity/example/example_0888/README.md), [B8](../../../functional_block_indicator_activity/example/example_0649/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B6](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Input bypass C1 · Output bypass C2 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0033/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 0.1uF · 4 × 100pF + 2 more | [B10](../../../functional_block_analog_capacitor/example/example_1625/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1626/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1627/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1628/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1629/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1630/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1631/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1632/README.md), [B18](../../../functional_block_analog_capacitor/example/example_1633/README.md), [B19](../../../functional_block_analog_capacitor/example/example_1634/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | DF5A5.6LFU · PMEG4005EJ | [B20](../../../functional_block_analog_diode/example/example_0579/README.md), [B21](../../../functional_block_analog_diode/example/example_0477/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10 · 100k | [B22](../../../functional_block_analog_rail_bias/example/example_1905/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1906/README.md), [B24](../../../functional_block_analog_rail_bias/example/example_1469/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R7 · 1k | [B25](../../../functional_block_analog_resistor/example/example_0881/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · 6.8mm_ML414H | [B26](../../../functional_block_battery_backup/example/example_0015/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U3 · LG580P | [B27](../../../functional_block_communication_gnss/example/example_0024/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch342/README.md) | U4 · CH342F<br>Local bypass C7 (inferred) | [B28](../../../functional_block_communication_usb_uart_ch342/example/example_0003/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1362/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × ~ | [B29](../../../functional_block_configuration_strap/example/example_1000/README.md), [B30](../../../functional_block_configuration_strap/example/example_1001/README.md), [B31](../../../functional_block_configuration_strap/example/example_0976/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | 2 × SMA_Edge | [B32](../../../functional_block_connector_coax/example/example_0030/README.md), [B33](../../../functional_block_connector_coax/example/example_0031/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J10 · 6 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2755/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B35](../../../functional_block_connector_header/example/example_2756/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J6 · 9 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_2757/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF + 1 more | [B37](../../../functional_block_power_supply_bypass/example/example_1074/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1075/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1345/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × 68nH | [B41](../../../functional_block_power_supply_inductor/example/example_0083/README.md), [B42](../../../functional_block_power_supply_inductor/example/example_0084/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 6V/0.75A/1.5A | [B43](../../../functional_block_programming_reset/example/example_0207/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD0402 · DT1042-04SO | [B44](../../../functional_block_protection_transient_suppression/example/example_0103/README.md), [B45](../../../functional_block_protection_transient_suppression/example/example_0104/README.md), [B46](../../../functional_block_protection_transient_suppression/example/example_0105/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × 1.0mm | [B47](../../../functional_block_test_contact/example/example_1087/README.md), [B48](../../../functional_block_test_contact/example/example_1088/README.md), [B49](../../../functional_block_test_contact/example/example_1089/README.md) |
<!-- pattern-examples:end -->
