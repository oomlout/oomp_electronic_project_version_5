<!-- atlas-category:start -->
# LED current-limiting resistor · Myo Ware LED Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0209 · 444351

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/README.md) · [Board pattern](../../../board_pattern_display_shield_analog/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_myo_ware_led_shield_myo_ware_led_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 330 | 1 → Net-(D1-PadA), 2 → VBUS | Only D1 and R3 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0507/README.md) |
| R5 | 330 | 1 → Net-(U1-STAT), 2 → Net-(D2-PadA) | Only D2 and R5 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0506/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
