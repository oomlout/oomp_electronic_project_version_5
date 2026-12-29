<!-- atlas-category:start -->
# Local bypass capacitor · AudioAmpUNIT

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0931 · 4a17f9

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/README.md) · [Board pattern](../../../board_pattern_audio_amplifier/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100u | 1 → GND, 2 → +5V | Recorded association with U1 at VDD on +5V | [B1](../../../functional_block_audio_amplifier/example/example_0058/README.md) |
| C2 | 0.1u | 1 → GND, 2 → +5V | Recorded association with U1 at VDD on +5V | [B1](../../../functional_block_audio_amplifier/example/example_0058/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
