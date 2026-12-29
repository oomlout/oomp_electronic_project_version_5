<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Lil Soundie Audio Player

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0271 · 4bbca2

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lil_soundie_audio_player_spark_fun_lil_soundie_audio_player_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C12 | 0.1uF | 1 → DVDD, 2 → GND | Inferred association with U3 at VCC on DVDD | [B2](../../../functional_block_memory_flash_spi/example/example_0006/README.md) |
| C6 | 0.1uF | 1 → AVDD, 2 → GND | Inferred association with U2 at AVDD1 on AVDD | [B1](../../../functional_block_audio_decoder_vs1000/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
