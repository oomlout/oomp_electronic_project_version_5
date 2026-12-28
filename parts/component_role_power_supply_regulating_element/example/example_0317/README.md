<!-- atlas-category:start -->
# Regulating element · tsunami

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0317 · 66fd32

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM1117 | 1 → Net-(U1-ADJ), 2 → VCCA, 3 → REGINPUTS, 4 → VCCA | Primary device in power supply/linear regulator | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0074/README.md) |
| U2 | LM1117 | 1 → Net-(U2-ADJ), 2 → 3.3V, 3 → REGINPUTS, 4 → 3.3V | Primary device in power supply/linear regulator | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0075/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
