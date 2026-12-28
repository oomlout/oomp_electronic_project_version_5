<!-- atlas-category:start -->
# Reset switch · sparkfun nrf52832 breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0312 · f552a2

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | TACTILE_SWITCH_SMD_4_6X2_8MM | 1 → ~{RESET}, 2 → ~{RESET}, 3 → GND, 4 → GND | Switch connects reset to GND | [B19](../../../functional_block_programming_reset/example/example_0220/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
