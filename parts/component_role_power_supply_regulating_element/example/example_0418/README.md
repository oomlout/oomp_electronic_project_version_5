<!-- atlas-category:start -->
# Regulating element · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0418 · 85914d

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | LM1117 | 1 → N$29, 2 → 3.3V, 3 → REGINPUTS, 4 → 3.3V | Primary device in power supply/linear regulator | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0087/README.md) |
| U5 | LM1117 | 1 → N$25, 2 → VCCA, 3 → N$45, 4 → VCCA | Primary device in power supply/linear regulator | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0088/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
