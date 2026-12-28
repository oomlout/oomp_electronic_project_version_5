<!-- atlas-category:start -->
# Reset switch · DA16200 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0269 · d1a3bf

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | 1 → GND, 3 → ~{RESET} | Switch connects reset to GND | [B39](../../../functional_block_input_switch/example/example_0686/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
