<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun MP3 Breakout VS1033 D

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0926 · ffd8c6

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_mp3_breakout_vs1033_d_spark_fun_mp3_breakout_vs1033_d_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0053/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mp3_breakout_vs1033_d_spark_fun_mp3_breakout_vs1033_d_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 100nF | 1 → AVDD, 2 → AGND | Inferred association with U2 at AVDD1 on AVDD | [B1](../../../functional_block_audio_codec/example/example_0003/README.md) |
| C18 | 100nF | 1 → AVDD, 2 → AGND | Inferred association with U2 at AVDD2 on AVDD | [B1](../../../functional_block_audio_codec/example/example_0003/README.md) |
| C19 | 100nF | 1 → AVDD, 2 → AGND | Inferred association with U2 at AVDD3 on AVDD | [B1](../../../functional_block_audio_codec/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
