<!-- atlas-category:start -->
# Output bypass capacitor · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0103 · 28b546

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_red_board_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 10uF | + → 3.3V, - → GND | Recorded association with U2 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) |
| C7 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0018/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
