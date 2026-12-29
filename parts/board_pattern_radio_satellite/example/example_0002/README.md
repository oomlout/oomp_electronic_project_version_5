<!-- pattern-examples:start -->
# Satellite Transceiver Breakout Swarm M138 · example_0002

[board_pattern_radio_satellite](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8a91b)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e8a91b modules">](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/README.md#inside-the-board)

Source · sparkfun · e8a91b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_satellite_transceiver_swarm_m138_satellite_transceiver_breakout_swarm_m138_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U1 · CH340E_MSOP10<br>Local bypass C1 | [B1](../../../functional_block_communication_usb_uart_ch340/example/example_0031/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · Yellow | [B2](../../../functional_block_indicator_activity/example/example_0919/README.md), [B3](../../../functional_block_indicator_activity/example/example_0920/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Output bypass C8 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0150/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C10 · 10nF | [B5](../../../functional_block_analog_capacitor/example/example_1709/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 100k · 2 × 1M + 1 more | [B6](../../../functional_block_analog_rail_bias/example/example_1989/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_1994/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1995/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1996/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1990/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1991/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1992/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1993/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × 20V/4.2A/52mΩ/1.4W · 2 × TRANS_PNP_DUALSOT-363 | [B14](../../../functional_block_analog_transistor/example/example_0337/README.md), [B15](../../../functional_block_analog_transistor/example/example_0338/README.md), [B16](../../../functional_block_analog_transistor/example/example_0339/README.md), [B17](../../../functional_block_analog_transistor/example/example_0340/README.md) |
| [Satellite](../../../../navigation/functional_block/communication/satellite/m138/README.md) | U2 · SWARM_M138_TRANSCEIVER_MAIN | [B18](../../../functional_block_communication_satellite_m138/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-COMBO_2_NC_TRACE · JUMPER-SMT_2_NC_TRACE_SILK + 2 more | [B19](../../../functional_block_configuration_strap/example/example_1044/README.md), [B20](../../../functional_block_configuration_strap/example/example_1045/README.md), [B21](../../../functional_block_configuration_strap/example/example_1046/README.md), [B22](../../../functional_block_configuration_strap/example/example_1047/README.md), [B23](../../../functional_block_configuration_strap/example/example_1048/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | 2 × U.FL · GPS + 1 more | [B24](../../../functional_block_connector_antenna/example/example_0019/README.md), [B25](../../../functional_block_connector_antenna/example/example_0020/README.md), [B26](../../../functional_block_connector_antenna/example/example_0021/README.md), [B27](../../../functional_block_connector_antenna/example/example_0022/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP1 · USB_SOLDER_PADS | [B28](../../../functional_block_connector_contact/example/example_0436/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | 2 × STAND-OFF-REFLOW-M2.5_1.5MM_TALL | [B29](../../../functional_block_connector_electrical_standoff/example/example_0026/README.md), [B30](../../../functional_block_connector_electrical_standoff/example/example_0026/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J2 · 4 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2846/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_C_2-LAYER_PADS | [B32](../../../functional_block_connector_usb/example/example_0372/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B33](../../../functional_block_power_supply_bypass/example/example_1384/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 2 × 100uF + 1 more | [B34](../../../functional_block_power_supply_bypass/example/example_1385/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1385/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_1386/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1386/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_1387/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | VCC0 · TEST-POINT3X5 | [B39](../../../functional_block_test_contact/example/example_1129/README.md) |
<!-- pattern-examples:end -->
