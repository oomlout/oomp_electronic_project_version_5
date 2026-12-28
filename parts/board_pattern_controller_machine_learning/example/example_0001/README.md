<!-- pattern-examples:start -->
# Spark Fun Tensor Flow Ambiq Apollo3 · example_0001

[board_pattern_controller_machine_learning](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ab76dc modules">](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md#inside-the-board)

Source · sparkfun · ab76dc · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y2 · 32.768kHz | [B1](../../../functional_block_clock_crystal/example/example_0162/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0138/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 2 more | [B3](../../../functional_block_indicator_activity/example/example_0782/README.md), [B4](../../../functional_block_indicator_activity/example/example_0783/README.md), [B5](../../../functional_block_indicator_activity/example/example_0784/README.md), [B6](../../../functional_block_indicator_activity/example/example_0785/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R12 · 4.7k | [B7](../../../functional_block_communication_i2c_pullups/example/example_0263/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/artemis/README.md) | U5 · ARTEMIS_MODULESMD | [B8](../../../functional_block_controller_module_artemis/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U3 · 1.8V<br>Input bypass C22 · Output bypass C23 | [B9](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0032/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis2dh12/README.md) | U2 · LIS2DH12<br>Local bypass C20 · Local bypass C21 · Local bypass C4 | [B10](../../../functional_block_sensor_motion_lis2dh12/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 1nF | [B11](../../../functional_block_analog_capacitor/example/example_1443/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1444/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1445/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1A/23V/620mV | [B14](../../../functional_block_analog_diode/example/example_0508/README.md), [B15](../../../functional_block_analog_diode/example/example_0509/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 100k + 2 more | [B16](../../../functional_block_analog_rail_bias/example/example_1672/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1673/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1674/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1675/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1424/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1676/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | 2 × SPH0641LM4H-1 | [B22](../../../functional_block_audio_microphone/example/example_0027/README.md), [B23](../../../functional_block_audio_microphone/example/example_0028/README.md) |
| [Holder](../../../../navigation/functional_block/battery/holder/README.md) | BT1 · BATTERY-20MM_SMD_4LEGS_OVERPASTE_INNER | [B24](../../../functional_block_battery_holder/example/example_0004/README.md) |
| [Camera](../../../../navigation/functional_block/connector/camera/README.md) | J7 · CAMERA-HIMAX | [B25](../../../functional_block_connector_camera/example/example_0005/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_2482/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | J1 · 5 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_2971/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J3 · 5 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_2483/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J5 · 2 × 5 · 1.27 mm | [B29](../../../functional_block_connector_header_swd/example/example_0032/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF · 1.0uF | [B30](../../../functional_block_power_supply_bypass/example/example_1257/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_1257/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1258/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0967/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S3 · RESET | [B34](../../../functional_block_programming_reset/example/example_0184/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 7 × TEST-POINT3X5 | [B35](../../../functional_block_test_contact/example/example_0766/README.md), [B36](../../../functional_block_test_contact/example/example_0771/README.md), [B37](../../../functional_block_test_contact/example/example_0892/README.md), [B38](../../../functional_block_test_contact/example/example_0893/README.md), [B39](../../../functional_block_test_contact/example/example_0894/README.md), [B40](../../../functional_block_test_contact/example/example_0895/README.md), [B41](../../../functional_block_test_contact/example/example_0586/README.md) |
<!-- pattern-examples:end -->
