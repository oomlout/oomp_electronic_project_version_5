<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun Spectral Sensor - AS7343 (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0257 · 7024c6

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_spectral/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_spectral_sensor_breakout_as7343_qwiic_spark_fun_as7343_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VIN on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0019/README.md) |
| C5 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VIN on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0019/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
