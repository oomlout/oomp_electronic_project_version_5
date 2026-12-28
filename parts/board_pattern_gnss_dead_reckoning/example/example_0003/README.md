<!-- pattern-examples:start -->
# Spark Fun GPS ZED F9 K · example_0003

[board_pattern_gnss_dead_reckoning](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd1177)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bd1177 modules">](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/README.md#inside-the-board)

Source · sparkfun · bd1177 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gnss_dead_reckoning_zed_f9_k_spark_fun_gps_zed_f9_k_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pulse](../../../../navigation/functional_block/input/pulse/README.md) | U1 · DUAL-OPTO_HCPL-073LSOIC-8<br>Local bypass C1 (inferred) | [B1](../../../functional_block_input_pulse/example/example_0002/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_C_2-LAYER_PADS | [B2](../../../functional_block_connector_usb/example/example_0333/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0154/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 4 × 33 | [B4](../../../functional_block_configuration_resistor_network/example/example_0358/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0359/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0360/README.md), [B7](../../../functional_block_configuration_resistor_network/example/example_0361/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R16 · 4.7k | [B8](../../../functional_block_communication_i2c_pullups/example/example_0290/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 3 × BLUE | [B9](../../../functional_block_indicator_activity/example/example_0820/README.md), [B10](../../../functional_block_indicator_activity/example/example_0821/README.md), [B11](../../../functional_block_indicator_activity/example/example_0822/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B12](../../../functional_block_indicator_status_power/example/example_0315/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U5 · 3.3V<br>Input bypass C9 · Output bypass C10 · Output bypass C2 · Output bypass C5 | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0132/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1nF · 47pF | [B14](../../../functional_block_analog_capacitor/example/example_1498/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1499/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1500/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 15V · 0.5A/40V/420mV | [B17](../../../functional_block_analog_diode/example/example_0528/README.md), [B18](../../../functional_block_analog_diode/example/example_0529/README.md), [B19](../../../functional_block_analog_diode/example/example_0530/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 910 · 100K | [B20](../../../functional_block_analog_rail_bias/example/example_1794/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1795/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1796/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 3.3k · 2 × 27 + 2 more | [B23](../../../functional_block_analog_resistor/example/example_1099/README.md), [B24](../../../functional_block_analog_resistor/example/example_1100/README.md), [B25](../../../functional_block_analog_resistor/example/example_1101/README.md), [B26](../../../functional_block_analog_resistor/example/example_1102/README.md), [B27](../../../functional_block_analog_resistor/example/example_1103/README.md), [B28](../../../functional_block_analog_resistor/example/example_1104/README.md), [B29](../../../functional_block_analog_resistor/example/example_1105/README.md), [B30](../../../functional_block_analog_resistor/example/example_1106/README.md), [B31](../../../functional_block_analog_resistor/example/example_1107/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT1 · ML414H_IV01E_BATTERY | [B32](../../../functional_block_battery_backup/example/example_0020/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U2 · U-BLOX_ZED_F9K | [B33](../../../functional_block_communication_gnss/example/example_0018/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SPI0 · JUMPER-SMT_2_NO_SILK | [B34](../../../functional_block_configuration_strap/example/example_1039/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | E1 · ANTENNA-SMA-GROUNDEDEDGE_SMA | [B35](../../../functional_block_connector_coax/example/example_0024/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J7 · 6 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_2605/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B38](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 120Ω | [B40](../../../functional_block_power_supply_ferrite/example/example_0151/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | PESD0402-0402 · PRTR5V0U2F | [B41](../../../functional_block_protection_transient_suppression/example/example_0088/README.md), [B42](../../../functional_block_protection_transient_suppression/example/example_0089/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3X5 | [B43](../../../functional_block_test_contact/example/example_0626/README.md) |
<!-- pattern-examples:end -->
