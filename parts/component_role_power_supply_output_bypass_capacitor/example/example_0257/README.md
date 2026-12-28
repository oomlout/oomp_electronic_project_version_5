<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Micro View

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0257 · 6b229a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/README.md) · [Board pattern](../../../board_pattern_display_controller_oled/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U2 at OUT on 5V | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0080/README.md) |
| C7 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U2 at OUT on 5V | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0080/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0009/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0009/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
