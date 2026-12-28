<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Micro Mod Input and Display Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0532 · eaa3a9

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/README.md) · [Board pattern](../../../board_pattern_display_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_input_and_display_carrier_spark_fun_micro_mod_input_and_display_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VIN, 2 → GND | Recorded association with U5 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0003/README.md) |
| C13 | 0.22uF | 1 → VIN, 2 → GND | Inferred association with U5 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0003/README.md) |
| C2 | 10uF | + → VIN, - → GND | Recorded association with U5 at IN on VIN | [B4](../../../functional_block_power_supply_linear_regulator_ap7361c/example/example_0003/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
