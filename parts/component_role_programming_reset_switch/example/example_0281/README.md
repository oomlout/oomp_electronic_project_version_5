<!-- atlas-category:start -->
# Reset switch · Xbee shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset switch](../../README.md)

component_role_programming_reset_switch · example_0281 · dcfccf

Lets the user drive a reset input to its asserted level.

[Board overview](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset switch principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| S1 | SWITCH-MOMENTARY-2SMD | 1 → GND, 3 → RST | Switch connects reset to GND | [B20](../../../functional_block_input_switch/example/example_0697/README.md) |

Trace the switch to the reset pin and establish the other contact's rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
