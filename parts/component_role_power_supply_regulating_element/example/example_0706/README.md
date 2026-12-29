<!-- atlas-category:start -->
# Regulating element · SparkFun Hydrogen Sulfide Gas Sensor - GM-602B (Qwiic)

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0706 · deffe6

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_602_b_current/README.md) · [Board pattern](../../../board_pattern_sensor_gas_hydrogen_sulfide/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_602_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC2 | RT9080N-08GJ5 | 1 → 3.3V, 2 → GND, 3 → 3.3V, 4 → Net-(IC2-SNS), 5 → VH | Primary device in power supply/linear regulator/rt9080 | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0034/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
