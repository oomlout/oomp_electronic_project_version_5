<!-- atlas-category:start -->
# Output bypass capacitor · Black Board Artemis ATP

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0189 · 4be990

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C16 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at OUT on 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0052/README.md) |
| C6 | 10uF | + → 3.3V, - → GND | Recorded association with U3 at OUT on 3.3V | [B10](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0052/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
