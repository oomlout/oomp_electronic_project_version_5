<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Stepoko

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0627 · fcf525

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/README.md) · [Board pattern](../../../board_pattern_controller_cnc/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_stepoko_spark_fun_stepoko_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C42 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U10 at OUT on VCC | [B21](../../../functional_block_power_supply_linear_regulator/example/example_0128/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
