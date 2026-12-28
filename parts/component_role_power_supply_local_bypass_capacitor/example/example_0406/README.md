<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit UDA1334 I2 S DAC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0406 · 702cc9

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0024/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_uda1334_a_i2_s_stereo_dac_pcb_adafruit_uda1334_i2_s_dac_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → Net-(FB1-P$1), 2 → AGND | Recorded association with U1 at VDDA on Net-(FB1-P$1) | [B1](../../../functional_block_audio_dac/example/example_0004/README.md) |
| C2 | 10uF | 1 → Net-(FB1-P$1), 2 → AGND | Recorded association with U1 at VDDA on Net-(FB1-P$1) | [B1](../../../functional_block_audio_dac/example/example_0004/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDD on 3.3V | [B1](../../../functional_block_audio_dac/example/example_0004/README.md) |
| C4 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDD on 3.3V | [B1](../../../functional_block_audio_dac/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
