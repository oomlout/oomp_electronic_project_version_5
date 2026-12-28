<!-- atlas-category:start -->
# Reset switch · Red Board Artemis

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0146 · 738ab1

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | MOMENTARY-SWITCH-SPST-SMD-5.2-TALL-REDUNDANT | 1 → GND, 2 → GND, 3 → !RESET, 4 → !RESET | Switch connects reset to GND | [B47](../../../functional_block_input_switch/example/example_0555/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
