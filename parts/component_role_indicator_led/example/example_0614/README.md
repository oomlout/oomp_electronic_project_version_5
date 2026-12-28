<!-- atlas-category:start -->
# Indicator LED · XBee Explorer USB

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [Indicator LED](../../README.md)

component_role_indicator_led · example_0614 · ab2406

Shows power, activity or state.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/README.md) · [Board pattern](../../../board_pattern_radio_xbee/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_usb_xbee_explorer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Indicator LED principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D1 | RED | A → Net-(D1-PadA), C → TXLED | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| D2 | RED | A → Net-(D2-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| D3 | GREEN | A → Net-(D3-PadA), C → Net-(U4-CBUS1) | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |
| D4 | GREEN | A → Net-(D4-PadA), C → GND | Two-terminal LED in an indicator circuit | [B6](../../../functional_block_indicator_status_xbee/example/example_0002/README.md) |

Trace the current path to the circuit whose state it displays. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
