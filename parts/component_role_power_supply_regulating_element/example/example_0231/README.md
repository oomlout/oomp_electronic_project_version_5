<!-- atlas-category:start -->
# Regulating element · PCM1803 A Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0231 · 47af0e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0016/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 5V_REG | 1 → VCC, 2 → GND, 3 → VCC, 5 → 5V | Primary device in power supply/linear regulator | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0063/README.md) |
| U2 | 3.3V_REG | 1 → 5V, 2 → DGND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0062/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
