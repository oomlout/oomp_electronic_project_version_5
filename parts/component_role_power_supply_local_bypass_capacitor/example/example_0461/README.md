<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Si4703 Eval

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0461 · 7e0f2f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/README.md) · [Board pattern](../../../board_pattern_radio_receiver/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_si4703_fm_tuner_evaluation_board_spark_fun_si4703_eval_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → GND, 2 → 3.3V | Inferred association with U3 at VDD on 3.3V | [B3](../../../functional_block_audio_amplifier/example/example_0047/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
