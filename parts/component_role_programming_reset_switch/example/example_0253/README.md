<!-- atlas-category:start -->
# Reset switch · F9 P Carrier Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0253 · c66d18

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | Reset | 1 → GND, 2 → GND, 3 → !RESET!, 4 → !RESET! | Switch connects reset to GND | [B50](../../../functional_block_programming_reset/example/example_0198/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
