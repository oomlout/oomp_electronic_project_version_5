<!-- pattern-examples:start -->
# SparkFun Allband GNSS RTK Breakout - mosaic-G5 P3 · example_0033

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce13b9)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ce13b9 modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/README.md#inside-the-board)

Source · sparkfun · ce13b9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_mosaic_g5_p3_spark_fun_gnss_mosaic_g5_p3_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Power and data · JST](../../../../navigation/functional_block/connector/power_and_data/jst/1_25_mm/README.md) | J8 · 4 pads · 1.25 mm | [B1](../../../functional_block_connector_jst/example/example_0105/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | USB_C_Receptacle · RFCMF1220100M4T | [B2](../../../functional_block_connector_usb/example/example_0354/README.md), [B26](../../../functional_block_connector_usb/example/example_0355/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | Blue · White + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0861/README.md), [B5](../../../functional_block_indicator_activity/example/example_0862/README.md), [B6](../../../functional_block_indicator_activity/example/example_0863/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B4](../../../functional_block_indicator_status_power/example/example_0328/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Input bypass C1 · Output bypass C14 | [B7](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0031/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 4 × DF5A5.6LFU · 2 × BAT60A | [B8](../../../functional_block_analog_diode/example/example_0471/README.md), [B9](../../../functional_block_analog_diode/example/example_0472/README.md), [B10](../../../functional_block_analog_diode/example/example_0563/README.md), [B11](../../../functional_block_analog_diode/example/example_0564/README.md), [B12](../../../functional_block_analog_diode/example/example_0565/README.md), [B13](../../../functional_block_analog_diode/example/example_0566/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R9 · 100k | [B14](../../../functional_block_analog_rail_bias/example/example_1469/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U3 · mosaic-G5 P3 | [B15](../../../functional_block_communication_gnss/example/example_0021/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × ~ · REF + 2 more | [B16](../../../functional_block_configuration_strap/example/example_0978/README.md), [B17](../../../functional_block_configuration_strap/example/example_0979/README.md), [B18](../../../functional_block_configuration_strap/example/example_0980/README.md), [B19](../../../functional_block_configuration_strap/example/example_0981/README.md), [B20](../../../functional_block_configuration_strap/example/example_0976/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | SMA_Edge · U.FL | [B21](../../../functional_block_connector_coax/example/example_0028/README.md), [B22](../../../functional_block_connector_coax/example/example_0029/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 11 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2166/README.md), [B25](../../../functional_block_connector_header/example/example_2690/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J4 · 10 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_2689/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 22uF + 1 more | [B27](../../../functional_block_power_supply_bypass/example/example_1074/README.md), [B30](../../../functional_block_power_supply_bypass/example/example_1344/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_1345/README.md) |
| [VUSB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF | [B28](../../../functional_block_power_supply_bypass/example/example_1171/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1172/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | L1 · 470 Ohm | [B32](../../../functional_block_power_supply_ferrite/example/example_0157/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 6V/0.5A/1A | [B33](../../../functional_block_programming_reset/example/example_0162/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × PESD0402 · DT1042-04SO | [B34](../../../functional_block_protection_transient_suppression/example/example_0098/README.md), [B35](../../../functional_block_protection_transient_suppression/example/example_0099/README.md), [B36](../../../functional_block_protection_transient_suppression/example/example_0100/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × 1.0mm · 1.25mm | [B37](../../../functional_block_test_contact/example/example_1067/README.md), [B38](../../../functional_block_test_contact/example/example_1068/README.md), [B39](../../../functional_block_test_contact/example/example_1069/README.md), [B40](../../../functional_block_test_contact/example/example_1070/README.md), [B41](../../../functional_block_test_contact/example/example_1071/README.md) |
<!-- pattern-examples:end -->
