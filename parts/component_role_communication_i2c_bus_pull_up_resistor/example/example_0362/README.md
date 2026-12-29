<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun MPU 9250 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0362 · bcf978

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_mpu_9250_breakout_spark_fun_mpu_9250_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mpu_9250_breakout_spark_fun_mpu_9250_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → SDA/SDI, 2 → VDDIO | Direct pull-up to VDDIO | [B3](../../../functional_block_communication_i2c_bias/example/example_0012/README.md) |
| R2 | 10K | 1 → SCL/SCLK, 2 → VDDIO | Direct pull-up to VDDIO | [B4](../../../functional_block_communication_i2c_bias/example/example_0013/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
