<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Micro Pressure Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0206 · 900173

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_micro_pressure_sensor_spark_fun_micro_pressure_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_fluid_pressure/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_pressure_sensor_spark_fun_micro_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 2.2k | 1 → 3.3V, 2 → ~{RESET} | Reset connected to 3.3V | [B7](../../../functional_block_programming_reset_bias/example/example_0136/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
