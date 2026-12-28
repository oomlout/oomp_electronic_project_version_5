<!-- atlas-category:start -->
# Output bypass capacitor · Sparkfun Mi P Pro Mini Pack

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0170 · 43bf0b

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at OUT on VCC | [B6](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0005/README.md) |
| C13 | 10uF | A → VCC, C → GND | Recorded association with U2 at OUT on VCC | [B6](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0005/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
