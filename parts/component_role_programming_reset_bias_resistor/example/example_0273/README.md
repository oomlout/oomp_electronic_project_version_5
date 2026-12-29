<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun T5403 Barometer Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0273 · b8811a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_t5403_barometric_breakout_spark_fun_t5403_barometer_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_t5403_barometric_breakout_spark_fun_t5403_barometer_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10k | 1 → ~{RST}/&amp;SS, 2 → VCC | Reset connected to VCC | [B2](../../../functional_block_analog_rail_bias/example/example_1781/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
