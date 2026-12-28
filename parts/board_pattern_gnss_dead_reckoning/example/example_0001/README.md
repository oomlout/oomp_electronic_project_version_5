<!-- pattern-examples:start -->
# Spark Fun ZED F9 R u FL · example_0001

[board_pattern_gnss_dead_reckoning](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b6580)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2b6580 modules">](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md#inside-the-board)

Source · sparkfun · 2b6580 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pulse](../../../../navigation/functional_block/input/pulse/README.md) | U1 · DUAL-OPTO_HCPL-073LSOIC-8<br>Local bypass C1 (inferred) | [B1](../../../functional_block_input_pulse/example/example_0001/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J2 · USB_C_2-LAYER_PADS | [B2](../../../functional_block_connector_usb/example/example_0245/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0044/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 4 × 33 | [B4](../../../functional_block_configuration_resistor_network/example/example_0344/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0345/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0340/README.md), [B7](../../../functional_block_configuration_resistor_network/example/example_0347/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R16 · 2.2K | [B8](../../../functional_block_communication_i2c_pullups/example/example_0173/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 3 × BLUE | [B9](../../../functional_block_indicator_activity/example/example_0514/README.md), [B10](../../../functional_block_indicator_activity/example/example_0515/README.md), [B11](../../../functional_block_indicator_activity/example/example_0516/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B12](../../../functional_block_indicator_status_power/example/example_0187/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U5 · 3.3V<br>Input bypass C9 · Output bypass C10 · Output bypass C12 · Output bypass C2 · Output bypass C5 | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0094/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 1nF · 2.2uF + 1 more | [B14](../../../functional_block_analog_capacitor/example/example_1498/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1499/README.md), [B16](../../../functional_block_analog_capacitor/example/example_1495/README.md), [B17](../../../functional_block_analog_capacitor/example/example_1500/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 15V · 0.5A/40V/420mV | [B18](../../../functional_block_analog_diode/example/example_0528/README.md), [B19](../../../functional_block_analog_diode/example/example_0529/README.md), [B20](../../../functional_block_analog_diode/example/example_0530/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 910 · 100K | [B21](../../../functional_block_analog_rail_bias/example/example_1794/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1795/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_1796/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 3 × 3.3k · 2 × 27 + 2 more | [B24](../../../functional_block_analog_resistor/example/example_1099/README.md), [B25](../../../functional_block_analog_resistor/example/example_1100/README.md), [B26](../../../functional_block_analog_resistor/example/example_1101/README.md), [B27](../../../functional_block_analog_resistor/example/example_1102/README.md), [B28](../../../functional_block_analog_resistor/example/example_1103/README.md), [B29](../../../functional_block_analog_resistor/example/example_0705/README.md), [B30](../../../functional_block_analog_resistor/example/example_1105/README.md), [B31](../../../functional_block_analog_resistor/example/example_1106/README.md), [B32](../../../functional_block_analog_resistor/example/example_1107/README.md) |
| [Backup](../../../../navigation/functional_block/battery/backup/README.md) | BT2 · RELOWABLE_BATTERY_MS421R | [B33](../../../functional_block_battery_backup/example/example_0006/README.md) |
| [Gnss](../../../../navigation/functional_block/communication/gnss/README.md) | U6 · U-BLOX_ZED-F9R | [B34](../../../functional_block_communication_gnss/example/example_0009/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_2_NO_SILK | [B35](../../../functional_block_configuration_strap/example/example_0501/README.md), [B36](../../../functional_block_configuration_strap/example/example_1039/README.md) |
| [Coax](../../../../navigation/functional_block/connector/coax/README.md) | J1 · U.FL | [B37](../../../functional_block_connector_coax/example/example_0007/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J7 · 6 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_2605/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF | [B40](../../../functional_block_power_supply_bypass/example/example_1149/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1149/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | FB1 · 120Ω | [B42](../../../functional_block_power_supply_ferrite/example/example_0151/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | PESD0402-0402 · PRTR5V0U2F | [B43](../../../functional_block_protection_transient_suppression/example/example_0088/README.md), [B44](../../../functional_block_protection_transient_suppression/example/example_0089/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3X5 | [B45](../../../functional_block_test_contact/example/example_0626/README.md) |
<!-- pattern-examples:end -->
