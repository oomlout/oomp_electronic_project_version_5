<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MAX98357 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0329 · 59bf70

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0021/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B1](../../../functional_block_audio_amplifier/example/example_0012/README.md) |
| C2 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B1](../../../functional_block_audio_amplifier/example/example_0012/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
