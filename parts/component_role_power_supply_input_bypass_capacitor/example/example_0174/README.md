<!-- atlas-category:start -->
# Input bypass capacitor · PCM1803 A Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0174 · 47af0e

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at IN on VCC | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0063/README.md) |
| C2 | 10uF | A → VCC, C → GND | Recorded association with U1 at IN on VCC | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0063/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
