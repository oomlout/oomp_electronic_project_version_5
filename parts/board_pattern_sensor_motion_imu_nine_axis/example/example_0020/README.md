<!-- pattern-examples:start -->
# SparkFun 9DoF IMU Breakout - IM19 · example_0020

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d213b9)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d213b9 modules">](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md#inside-the-board)

Source · sparkfun · d213b9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Data only · JST](../../../../navigation/functional_block/connector/data/jst/1_25_mm/README.md) | J1 · 4 pads · 1.25 mm | [B1](../../../functional_block_connector_jst/example/example_0123/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB_C_Receptacle | [B2](../../../functional_block_connector_usb/example/example_0358/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · Red | [B3](../../../functional_block_indicator_status_power/example/example_0331/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U3 · RT9080-3.3<br>Input bypass C8 · Input bypass C9 · Output bypass C1 · Output bypass C10 · Output bypass C12 · Output bypass C2 · Output bypass C3 · Output bypass C4 | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/im19/README.md) | U2 · IM19 | [B5](../../../functional_block_sensor_motion_im19/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B6](../../../functional_block_analog_capacitor/example/example_1616/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1617/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × DF5A5.6LFU · 2 × BAT60A + 1 more | [B8](../../../functional_block_analog_diode/example/example_0571/README.md), [B9](../../../functional_block_analog_diode/example/example_0576/README.md), [B10](../../../functional_block_analog_diode/example/example_0572/README.md), [B11](../../../functional_block_analog_diode/example/example_0573/README.md), [B12](../../../functional_block_analog_diode/example/example_0574/README.md), [B13](../../../functional_block_analog_diode/example/example_0575/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k | [B14](../../../functional_block_analog_rail_bias/example/example_1469/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1898/README.md) |
| [Switch](../../../../navigation/functional_block/analog/switch/README.md) | U4 · 74HC4066BQ<br>Local bypass C13 (inferred) | [B16](../../../functional_block_analog_switch/example/example_0013/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_1075/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch342/README.md) | U1 · CH342F<br>Local bypass C5 (inferred) · Local bypass C6 (inferred) | [B17](../../../functional_block_communication_usb_uart_ch342/example/example_0002/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1172/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1075/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | CH342_EN · MEAS + 2 more | [B18](../../../functional_block_configuration_strap/example/example_0994/README.md), [B19](../../../functional_block_configuration_strap/example/example_0995/README.md), [B20](../../../functional_block_configuration_strap/example/example_0996/README.md), [B21](../../../functional_block_configuration_strap/example/example_0997/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 9 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2707/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J4 · 9 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2708/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · 6V/0.75A/1.5A | [B27](../../../functional_block_programming_reset/example/example_0202/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × 1.25mm | [B28](../../../functional_block_test_contact/example/example_1076/README.md), [B29](../../../functional_block_test_contact/example/example_1077/README.md), [B30](../../../functional_block_test_contact/example/example_1078/README.md) |
<!-- pattern-examples:end -->
