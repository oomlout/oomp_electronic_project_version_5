<!-- atlas-category:start -->
# Reset bias resistor · Zio Ultrasonic Distance Sensor

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0027 · 15a576

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0029/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R19 | 10K ±1% | 1 → NRST, 2 → +3V3 | Reset connected to +3V3 | [B2](../../../functional_block_programming_reset/example/example_0111/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
