<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Arcade Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0159 · 2ad0b3

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/README.md) · [Board pattern](../../../board_pattern_input_shield_arcade/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_arcade_bonnet_pcb_adafruit_arcade_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → +5V, 2 → GND | Inferred association with U1 at VDD on +5V | [B4](../../../functional_block_audio_amplifier/example/example_0004/README.md) |
| C2 | 10uF | 1 → +5V, 2 → GND | Inferred association with U1 at VDD on +5V | [B4](../../../functional_block_audio_amplifier/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
