<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun VR IMU Breakout BNO086 QWIIC

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0148 · 686b91

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_vr_imu_breakout_bno086_qwiic_spark_fun_vr_imu_breakout_bno086_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B9](../../../functional_block_analog_rail_bias/example/example_1777/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
