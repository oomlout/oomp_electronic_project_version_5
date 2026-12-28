<!-- atlas-category:start -->
# Output bypass capacitor · Purpletooth Jamboree

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0078 · 1ea811

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/README.md) · [Board pattern](../../../board_pattern_audio_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → 3.3V, C → GND | Recorded association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0001/README.md) |
| C2 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0001/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
