<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit I2 S Audio UDA1334 Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0212 · 3ac638

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/README.md) · [Board pattern](../../../board_pattern_audio_dac/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_i2_s_audio_bonnet_for_raspberry_pi_pcb_adafruit_i2_s_audio_uda1334_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → Net-(FB1-P$1), 2 → AGND | Recorded association with U1 at VDDA on Net-(FB1-P$1) | [B1](../../../functional_block_audio_dac_uda1334/example/example_0001/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDD on 3.3V | [B1](../../../functional_block_audio_dac_uda1334/example/example_0001/README.md) |
| C5 | 10uF | 1 → Net-(FB1-P$1), 2 → AGND | Recorded association with U1 at VDDA on Net-(FB1-P$1) | [B1](../../../functional_block_audio_dac_uda1334/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
