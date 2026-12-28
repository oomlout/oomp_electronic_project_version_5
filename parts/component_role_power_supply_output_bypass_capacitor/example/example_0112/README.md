<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Main Board Double

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0112 · 2ba73a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_double_spark_fun_main_board_double_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → 3.3V_QWIIC, 2 → GND | Recorded association with U4 at OUT on 3.3V_QWIIC | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0050/README.md) |
| C11 | 4.7uF | 1 → 3V3_MEAS, 2 → GND | Recorded association with U5 at OUT on 3V3_MEAS | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0051/README.md) |
| C6 | 10uF | 1 → 3V3_MEAS, 2 → GND | Recorded association with U5 at OUT on 3V3_MEAS | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0051/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
