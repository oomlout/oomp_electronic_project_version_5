<!-- atlas-category:start -->
# LED current-limiting resistor · Micro Mod Ethernet Function Board W5500

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0810 · fa03be

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R25 | 1k | 1 → Net-(D2-PadA), 2 → Net-(PWR_LED0-Pad1) | Only D2 and R25 share Net-(D2-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| R11 | 1k | 1 → Net-(D5-PadA), 2 → Net-(POE_LED0-Pad1) | Only D5 and R11 share Net-(D5-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0365/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
