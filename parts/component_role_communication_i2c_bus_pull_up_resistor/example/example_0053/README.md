<!-- atlas-category:start -->
# I²C bus pull-up resistor · Spark Fun Tri Axis Accel Breakout H3 LIS331 DL

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0053 · 1d46a3

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_h3_lis331_dl_spark_fun_tri_axis_accel_breakout_h3_lis331_dl_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_h3_lis331_dl_spark_fun_tri_axis_accel_breakout_h3_lis331_dl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7k | 1 → Net-(JP1-Pad3), 2 → SDA | Optional via JP1 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0125/README.md) |
| R3 | 4.7k | 1 → Net-(JP1-Pad1), 2 → SCL | Optional via JP1 to 3.3V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0125/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
