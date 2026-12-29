<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun VR IMU Breakout BNO086 QWIIC

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0192 · 686b91

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 4.7k | 1 → S_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0284/README.md) |
| R9 | 4.7k | 1 → S_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B4](../../../functional_block_communication_i2c_pullups/example/example_0284/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
