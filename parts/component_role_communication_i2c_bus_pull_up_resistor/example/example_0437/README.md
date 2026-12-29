<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Gyro Breakout L3 G4200 D

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0437 · e8b4db

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_angular_velocity/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0322/README.md) |
| R3 | 10k | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B1](../../../functional_block_communication_i2c_pullups/example/example_0322/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
