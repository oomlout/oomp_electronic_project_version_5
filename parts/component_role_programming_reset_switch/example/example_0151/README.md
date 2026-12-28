<!-- atlas-category:start -->
# Reset switch · nrf52840 breakout mdbt50q

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0151 · 788d4a

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52840_breakout_mdbt50_q_nrf52840_breakout_mdbt50q_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | RESET | 1 → GND, 2 → ~{RESET} | Switch connects reset to GND | [B3](../../../functional_block_programming_reset/example/example_0160/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
