<!-- atlas-category:start -->
# Output bypass capacitor · Mr Roboto

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0465 · bda88a

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/README.md) · [Board pattern](../../../board_pattern_display_controller_lcd/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mr_roboto_mr_roboto_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 68uF | A → VCC, C → GND | Inferred association with IC1 at OUT on VCC | [B1](../../../functional_block_power_supply_switching_converter_boost_ncp1402/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
