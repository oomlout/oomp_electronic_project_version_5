<!-- atlas-category:start -->
# Reset bias resistor · ADXL362 Wake On Shake

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0368 · fd0a22

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10k | 1 → 3.3V, 2 → RESET | Reset connected to 3.3V | [B14](../../../functional_block_programming_reset_bias/example/example_0182/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
