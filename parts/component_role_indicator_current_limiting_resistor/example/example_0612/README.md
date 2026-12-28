<!-- atlas-category:start -->
# LED current-limiting resistor · Lily Pad XBee

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0612 · ba2df0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_lily_pad_xbee_lily_pad_xbee_current/README.md) · [Board pattern](../../../board_pattern_radio_xbee/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lily_pad_xbee_lily_pad_xbee_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 330 | 1 → Net-(D1-PadA), 2 → RSSI | Only D1 and R2 share Net-(D1-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0819/README.md) |
| R1 | 330 | 1 → Net-(D2-PadA), 2 → ON | Only D2 and R1 share Net-(D2-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0819/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
