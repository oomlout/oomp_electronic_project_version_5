<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Voice Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0814 · e32465

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/README.md) · [Board pattern](../../../board_pattern_audio_codec/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_voice_bonnet_pcb_adafruit_voice_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C25 | 0.1uF | 1 → AVDD, 2 → GND | Inferred association with IC3 at AVDD on AVDD | [B28](../../../functional_block_audio_codec_wm8960/example/example_0002/README.md) |
| C3 | 0.1uF | 1 → AVDD, 2 → AGND | Inferred association with IC3 at AVDD on AVDD | [B28](../../../functional_block_audio_codec_wm8960/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
