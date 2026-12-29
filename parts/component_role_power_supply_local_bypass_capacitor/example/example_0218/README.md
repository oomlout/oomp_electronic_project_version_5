<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Qwiic Speaker Amp

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0218 · 3bd3a0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_speaker_amp_spark_fun_qwiic_speaker_amp_current/README.md) · [Board pattern](../../../board_pattern_audio_amplifier/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_speaker_amp_spark_fun_qwiic_speaker_amp_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 1.0uF | 1 → VCC, 2 → GND | Inferred association with U6 at AVDD on VCC | [B1](../../../functional_block_audio_amplifier/example/example_0042/README.md) |
| C16 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U6 at AVDD on VCC | [B1](../../../functional_block_audio_amplifier/example/example_0042/README.md) |
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with U6 at AVDD on VCC | [B1](../../../functional_block_audio_amplifier/example/example_0042/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
