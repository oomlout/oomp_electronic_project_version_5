<!-- atlas-category:start -->
# Local bypass capacitor · Qwiic MP3 Trigger

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0837 · ea41bb

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0045/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VCCIO, 2 → GND | Recorded association with U2 at VDDIO on VCCIO | [B1](../../../functional_block_audio_decoder_wt2003s/example/example_0001/README.md) |
| C9 | 1.0uF | 1 → VCCIO, 2 → GND | Recorded association with U2 at VDDIO on VCCIO | [B1](../../../functional_block_audio_decoder_wt2003s/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U4 at VCC on 3.3V | [B6](../../../functional_block_controller_microcontroller_attiny84/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
