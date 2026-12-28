<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun Thing Plus - RA6M5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0452 · c6430b

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_ra6m5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C14 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U4 at IN on VIN | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0028/README.md) |
| C20 | 10uF | 1 → VIN, 2 → GND | Inferred association with U4 at IN on VIN | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0028/README.md) |
| C17 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U6 at IN on VIN | [B9](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0029/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
