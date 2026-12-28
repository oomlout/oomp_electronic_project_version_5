<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit E Ink Bonnet for Raspberry Pi

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0035 · 0b993b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → +5V, 2 → GND | Inferred association with U1 at VDD on +5V | [B3](../../../functional_block_audio_amplifier/example/example_0001/README.md) |
| C2 | 10uF | 1 → +5V, 2 → GND | Inferred association with U1 at VDD on +5V | [B3](../../../functional_block_audio_amplifier/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
