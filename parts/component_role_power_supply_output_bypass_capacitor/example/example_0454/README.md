<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun Thing Plus - RP2350 (Ding and Dent)

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0454 · b96645

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0024/README.md) |
| C24 | 10uF | 1 → 3.3V_SW, 2 → GND | Recorded association with U9 at OUT on 3.3V_SW | [B12](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0025/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
