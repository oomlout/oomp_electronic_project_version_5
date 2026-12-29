<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun MAX30101 Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0265 · 733f16

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VIN on 3.3V | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md) |
| C5 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VIN on 3.3V | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md) |
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at IN on 3.3V | [B5](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
