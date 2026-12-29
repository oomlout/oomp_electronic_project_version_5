<!-- atlas-category:start -->
# Reset bias resistor · SparkFun Qwiic CCS811 and BME280

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0232 · a733a2

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 4.7k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B5](../../../functional_block_sensor_environmental_ccs811/example/example_0006/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
