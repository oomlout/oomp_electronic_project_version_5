<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun MAX30101 Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0279 · 733f16

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md) · [Board pattern](../../../board_pattern_sensor_heart_rate_optical/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 22uF | 1 → 5V, 2 → GND | Recorded association with U3 at OUT on 5V | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md) |
| C7 | 10uF | 1 → 5V, 2 → GND | Recorded association with U3 at OUT on 5V | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md) |
| C3 | 0.1uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B5](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md) |
| C4 | 10uF | 1 → 1.8V, 2 → GND | Recorded association with U1 at OUT on 1.8V | [B5](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
