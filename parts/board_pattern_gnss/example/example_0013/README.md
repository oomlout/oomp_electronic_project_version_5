<!-- pattern-examples:start -->
# Spark Fun GNSS Timing ZED F9 T · example_0013

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4afdf5 modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md#inside-the-board)

Source · sparkfun · 4afdf5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB Female Type C Connector | [B1](../../../functional_block_connector_usb/example/example_0247/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0078/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 4 × 33 | [B3](../../../functional_block_configuration_resistor_network/example/example_0348/README.md), [B4](../../../functional_block_configuration_resistor_network/example/example_0349/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0350/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0351/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R19 · 2.2k | [B7](../../../functional_block_communication_i2c_pullups/example/example_0176/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLU · GRN + 1 more | [B8](../../../functional_block_indicator_activity/example/example_0523/README.md), [B9](../../../functional_block_indicator_activity/example/example_0525/README.md), [B11](../../../functional_block_indicator_activity/example/example_0524/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D7 · RED | [B10](../../../functional_block_indicator_status_power/example/example_0209/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U5 · AP2112K-3.3V<br>Input bypass C13 · Output bypass C11 · Output bypass C12 · Output bypass C2 · Output bypass C7 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0095/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 47pF | [B13](../../../functional_block_analog_capacitor/example/example_1032/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1033/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 0.5A/40V/420mV | [B15](../../../functional_block_analog_diode/example/example_0409/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R15 · 100k | [B16](../../../functional_block_analog_rail_bias/example/example_1231/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 27OHM · 10Ω + 1 more | [B17](../../../functional_block_analog_resistor/example/example_0712/README.md), [B18](../../../functional_block_analog_resistor/example/example_0713/README.md), [B19](../../../functional_block_analog_resistor/example/example_0714/README.md), [B20](../../../functional_block_analog_resistor/example/example_0715/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | B1 · 6.8MM_COIN_CELL | [B21](../../../functional_block_battery_coin_cell/example/example_0022/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U3 · U-BLOX_ZED_F9T | [B22](../../../functional_block_communication_gnss/example/example_0010/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-COMBO_2_NC_TRACE | [B23](../../../functional_block_configuration_strap/example/example_0643/README.md), [B24](../../../functional_block_configuration_strap/example/example_0644/README.md), [B25](../../../functional_block_configuration_strap/example/example_0645/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | 3 × SMA | [B26](../../../functional_block_connector_coax/example/example_0010/README.md), [B27](../../../functional_block_connector_coax/example/example_0011/README.md), [B28](../../../functional_block_connector_coax/example/example_0012/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 6 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1787/README.md), [B30](../../../functional_block_connector_header/example/example_1788/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J1 · 6 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_1789/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 2.66Ω | [B32](../../../functional_block_power_supply_ferrite/example/example_0135/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | PESD0402-0402T · PRTR5V0U2F | [B33](../../../functional_block_protection_transient_suppression/example/example_0047/README.md), [B34](../../../functional_block_protection_transient_suppression/example/example_0058/README.md) |
<!-- pattern-examples:end -->
