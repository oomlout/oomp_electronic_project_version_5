<!-- atlas-category:start -->
# Regulating element · wavtrigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0322 · 68b822

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/README.md) · [Board pattern](../../../board_pattern_audio_playback/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wav_trigger_wavtrigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | V_REG_LM1117SOT223 | 1 → Net-(U1-ADJ), 2 → +5V, 3 → VIN, 4 → +5V | Primary device in power supply/linear regulator | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0078/README.md) |
| U2 | MIC5323-3.3 | 1 → +5V, 2 → GND, 3 → +5V, 4 → Net-(U2-BP), 5 → VCC | Primary device in power supply/linear regulator | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0077/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
