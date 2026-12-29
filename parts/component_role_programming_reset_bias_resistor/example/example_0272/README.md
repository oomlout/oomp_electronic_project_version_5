<!-- atlas-category:start -->
# Reset bias resistor · Qwiic IMU Bonobo

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0272 · b7dc4d

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_orientation/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B8](../../../functional_block_analog_rail_bias/example/example_1777/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
