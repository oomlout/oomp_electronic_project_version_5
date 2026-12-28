<!-- atlas-category:start -->
# Regulating element · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0633 · c6430b

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | RT9080-33GJ5 | 1 → VIN, 2 → GND, 3 → VREG_EN, 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0028/README.md) |
| U6 | RT9080-33GJ5 | 1 → VIN, 2 → GND, 3 → VREFEN, 5 → VREF1 | Primary device in power supply/linear regulator/rt9080 | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0029/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
