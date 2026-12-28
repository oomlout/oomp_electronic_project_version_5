<!-- atlas-category:start -->
# Input bypass capacitor · Spectacle Audio Output Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0522 · e46747

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 2.2uF | 1 → VIN, 2 → GND | Recorded association with U2 at IN on VIN | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0146/README.md) |
| C6 | 0.1uF | 1 → VIN, 2 → GND | Inferred association with U2 at IN on VIN | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0146/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
