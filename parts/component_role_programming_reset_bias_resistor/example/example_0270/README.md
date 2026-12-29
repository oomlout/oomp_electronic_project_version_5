<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Refrigerator Gas Sensor ZMOD4450

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0270 · b68908

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_refrigeration_gas_sensor_zmod4450_qwiic_spark_fun_refrigerator_gas_sensor_zmod4450_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_air_quality/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_refrigeration_gas_sensor_zmod4450_qwiic_spark_fun_refrigerator_gas_sensor_zmod4450_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 4.7k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B5](../../../functional_block_analog_rail_bias/example/example_0932/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
