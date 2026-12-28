<!-- atlas-category:start -->
# LED current-limiting resistor · gator bit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0300 · 5d778d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/README.md) · [Board pattern](../../../board_pattern_adapter/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R23 | 1k | 1 → GND, 2 → Net-(D11-PadC) | Only D11 and R23 share Net-(D11-PadC) | [B12](../../../functional_block_indicator_activity/example/example_0572/README.md) |
| R21 | 1k | 1 → GND, 2 → Net-(D7-PadC) | Only D7 and R21 share Net-(D7-PadC) | [B13](../../../functional_block_indicator_status_power/example/example_0232/README.md) |
| R22 | 1k | 1 → GND, 2 → Net-(D9-PadC) | Only D9 and R22 share Net-(D9-PadC) | [B14](../../../functional_block_indicator_activity/example/example_0573/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
