<!-- pattern-examples:start -->
# u-blox NEO-F10N · example_0001

[board_pattern_communication_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3053ef)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3053ef modules">](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/README.md#inside-the-board)

Source · sparkfun · 3053ef · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_u_blox_neo_f10_n_ublox_neo_f10n_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Antenna bias](../../../../navigation/functional_block/rf/antenna_bias/README.md) | L1 · 33nH | [B1](../../../functional_block_rf_antenna_bias/example/example_0001/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · 6.8mm_ML414H | [B2](../../../functional_block_battery_backup/example/example_0009/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/neo_f10n/README.md) | U3 · NEO-F10N<br>Local bypass C16 | [B3](../../../functional_block_communication_gnss_neo_f10n/example/example_0001/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B4](../../../functional_block_indicator_status_power/example/example_0191/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · Yellow | [B5](../../../functional_block_indicator_activity/example/example_0448/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C1 · Output bypass C2 · Output bypass C8 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0088/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × PMEG4005EJ | [B7](../../../functional_block_analog_diode/example/example_0374/README.md), [B8](../../../functional_block_analog_diode/example/example_0375/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1k | [B9](../../../functional_block_analog_rail_bias/example/example_1060/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1061/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · BSS138 | [B11](../../../functional_block_analog_transistor/example/example_0188/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U8 · CH340C<br>Local bypass C12 (inferred) | [B12](../../../functional_block_communication_usb_uart_ch340/example/example_0012/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_1005/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 5 × ~ · Measure | [B13](../../../functional_block_configuration_strap/example/example_0560/README.md), [B14](../../../functional_block_configuration_strap/example/example_0561/README.md), [B15](../../../functional_block_configuration_strap/example/example_0562/README.md), [B16](../../../functional_block_configuration_strap/example/example_0563/README.md), [B17](../../../functional_block_configuration_strap/example/example_0976/README.md), [B18](../../../functional_block_configuration_strap/example/example_0564/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 9 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1614/README.md), [B20](../../../functional_block_connector_header/example/example_1615/README.md) |
| [Sma](../../../../navigation/functional_block/connector/rf/sma/README.md) | J5 · Val** | [B21](../../../functional_block_connector_rf_sma/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_Receptacle | [B22](../../../functional_block_connector_usb/example/example_0215/README.md) |
| [3.3V_P rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C13 · 0.1uF | [B24](../../../functional_block_power_supply_bypass/example/example_1023/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L2 · 30Ohm | [B25](../../../functional_block_power_supply_ferrite/example/example_0128/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R12 · 10k | [B26](../../../functional_block_programming_reset_bias/example/example_0098/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD3V3L4UG · DT1042-04SO | [B27](../../../functional_block_protection_transient_suppression/example/example_0036/README.md), [B28](../../../functional_block_protection_transient_suppression/example/example_0037/README.md), [B29](../../../functional_block_protection_transient_suppression/example/example_0038/README.md) |
<!-- pattern-examples:end -->
