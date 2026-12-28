<!-- atlas-category:start -->
# LED current-limiting resistor · lte cat m1 shield sara r4

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0737 · e20525

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → Net-(U3-STAT), 2 → Net-(D2-PadC) | Only D2 and R2 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0910/README.md) |
| R5 | 1k | 1 → Net-(D4-PadA), 2 → 3.3V | Only D4 and R5 share Net-(D4-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0300/README.md) |
| R7 | 1k | 1 → Net-(Q2-C), 2 → Net-(D5-PadC) | Only D5 and R7 share Net-(D5-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0909/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
