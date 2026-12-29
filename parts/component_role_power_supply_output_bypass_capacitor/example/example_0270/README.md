<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun Spectral Sensor - AS7343 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0270 · 7024c6

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at VOUT on 1.8V | [B6](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0019/README.md) |
| C6 | 4.7uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at VOUT on 1.8V | [B6](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0019/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
