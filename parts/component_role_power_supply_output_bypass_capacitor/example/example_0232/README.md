<!-- atlas-category:start -->
# Output bypass capacitor · gator bit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0232 · 5d778d

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 22uF | 1 → 5V, 2 → GND | Recorded association with U1 at VOUT on 5V | [B2](../../../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0001/README.md) |
| C16 | 22uF | 1 → 5V, 2 → GND | Recorded association with U1 at VOUT on 5V | [B2](../../../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0001/README.md) |
| C9 | 22uF | 1 → 5V, 2 → GND | Recorded association with U1 at VOUT on 5V | [B2](../../../functional_block_power_supply_switching_converter_buck_boost_tps63070/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
