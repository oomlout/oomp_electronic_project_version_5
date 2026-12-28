<!-- atlas-category:start -->
# Reset switch · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0316 · f86e88

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S2 | MOMENTARY-SWITCH-SPST-SMD-6.2MM-TALL | A2 → !RESET, B2 → GND | Switch connects reset to GND | [B33](../../../functional_block_input_switch/example/example_0728/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
