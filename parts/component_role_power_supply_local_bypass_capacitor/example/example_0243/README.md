<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit PCM5122 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0243 · 416d50

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pcm5122_i2_s_dac_pcb_adafruit_pcm5122_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C19 | 10uF | 1 → AVDD, 2 → AGND | Inferred association with U1 at AVDD on AVDD | [B1](../../../functional_block_audio_dac/example/example_0003/README.md) |
| C21 | 0.1uF | 1 → AVDD, 2 → AGND | Inferred association with U1 at AVDD on AVDD | [B1](../../../functional_block_audio_dac/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
