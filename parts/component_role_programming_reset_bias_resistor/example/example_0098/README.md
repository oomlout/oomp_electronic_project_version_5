<!-- atlas-category:start -->
# Reset bias resistor · Micro Mod Artemis Processor Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0098 · 484015

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_micromod/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_artemis_processor_micro_mod_artemis_processor_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 100k | 1 → ~{RESET}, 2 → V_BATT | Reset connected to V_BATT | [B26](../../../functional_block_programming_reset_bias/example/example_0105/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
