<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Mini Gen

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0289 · 76a106

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/README.md) · [Board pattern](../../../board_pattern_analog_signal_generator/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mini_gen_spark_fun_mini_gen_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 10uF | A → VCC, C → DGND | Recorded association with U2 at OUT on VCC | [B4](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0011/README.md) |
| C3 | 0.1uF | 1 → VCC, 2 → DGND | Recorded association with U2 at OUT on VCC | [B4](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0011/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
