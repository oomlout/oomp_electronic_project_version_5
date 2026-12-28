<!-- atlas-category:start -->
# Reset switch · n RF9160 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0251 · c3fda1

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf9160_thing_plus_n_rf9160_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SW1 | MOMENTARY-SWITCH-SPST-SMD-4.6X2.8MM | 1 → ~{RESET}, 2 → ~{RESET}, 3 → GND, 4 → GND | Switch connects reset to GND | [B58](../../../functional_block_input_switch/example/example_0537/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
