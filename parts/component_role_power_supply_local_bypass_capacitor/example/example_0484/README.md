<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0484 · 85914d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 0.1uF | 1 → 3.3V, 2 → DGND | Inferred association with U3 at VDDIO on 3.3V | [B1](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0001/README.md) |
| C16 | 0.1uF | 1 → 3.3V, 2 → DGND | Inferred association with U3 at VDDIO on 3.3V | [B1](../../../functional_block_controller_microcontroller_atsams70nxxaan/example/example_0001/README.md) |
| C36 | 0.1uF | 1 → 3.3V, 2 → DGND | Inferred association with U7 at DVDD on 3.3V | [B126](../../../functional_block_audio_codec_adau1328/example/example_0001/README.md) |
| C62 | 1.0uF | 1 → 3.3V, 2 → DGND | Inferred association with U7 at DVDD on 3.3V | [B126](../../../functional_block_audio_codec_adau1328/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
