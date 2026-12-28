<!-- atlas-category:start -->
# LED current-limiting resistor · XBee Explorer USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0551 · ab2406

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/README.md) · [Board pattern](../../../board_pattern_radio_xbee/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R4 | 1k | 1 → 3.3V, 2 → Net-(D1-PadA) | Only D1 and R4 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| R6 | 1k | 1 → Net-(D2-PadA), 2 → 5V | Only D2 and R6 share Net-(D2-PadA) | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| R8 | 1k | 1 → 3.3V, 2 → Net-(D3-PadA) | Only D3 and R8 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| R7 | 330 | 1 → Net-(D4-PadA), 2 → Net-(R7-Pad2) | Only D4 and R7 share Net-(D4-PadA) | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
