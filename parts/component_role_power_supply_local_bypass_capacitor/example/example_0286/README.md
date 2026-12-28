<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun MP3 Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0286 · 4eaf0d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C15 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at AVDD2 on 3.3V | [B2](../../../functional_block_audio_codec_vs1053/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
