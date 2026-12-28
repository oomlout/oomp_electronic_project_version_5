<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Si4707 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0314 · 55f248

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/README.md) · [Board pattern](../../../board_pattern_radio_receiver/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_si4707_breakout_spark_fun_si4707_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3.3V, 2 → GND | Inferred association with U3 at VDD on 3.3V | [B3](../../../functional_block_audio_amplifier/example/example_0043/README.md) |
| C1 | 22nF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B11](../../../functional_block_communication_radio_si4707/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
