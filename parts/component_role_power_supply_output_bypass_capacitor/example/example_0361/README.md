<!-- atlas-category:start -->
# Output bypass capacitor · SAMD21 Pro RF

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0361 · 94df72

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U6 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0119/README.md) |
| C13 | 10uF | + → 3.3V, - → GND | Recorded association with U6 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0119/README.md) |
| C14 | 0.1uF | 1 → GND, 2 → 3.3V | Recorded association with U6 at OUT on 3.3V | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0119/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
