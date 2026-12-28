<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Tsunami Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0193 · 85914d

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_tsunami_super_wav_trigger_qwiic_spark_fun_tsunami_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 100k | 1 → NRESET, 2 → 3.3V | Reset connected to 3.3V | [B172](../../../functional_block_programming_reset_bias/example/example_0130/README.md) |
| R3 | 10k | 1 → NRESET, 2 → 3.3V | Reset connected to 3.3V | [B173](../../../functional_block_programming_reset_bias/example/example_0131/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
