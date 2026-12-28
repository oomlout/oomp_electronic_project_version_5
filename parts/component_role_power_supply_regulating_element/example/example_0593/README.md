<!-- atlas-category:start -->
# Regulating element · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0593 · b96645

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | RT9080-33GJ5 | 1 → VIN, 2 → GND, 3 → EN, 5 → 3.3V | Primary device in power supply/linear regulator/rt9080 | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0024/README.md) |
| U9 | RT9080-33GJ5 | 1 → VIN, 2 → GND, 3 → PERIPH_POW, 5 → 3.3V_SW | Primary device in power supply/linear regulator/rt9080 | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0025/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
