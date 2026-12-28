<!-- atlas-category:start -->
# Local bypass capacitor · XBee Explorer Dongle

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0747 · cd881f

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/README.md) · [Board pattern](../../../board_pattern_radio_xbee/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C11 | 0.1uF | 1 → 3V-INT, 2 → GND | Recorded association with U4 at VCCIO on 3V-INT | [B3](../../../functional_block_communication_usb_uart_ft231xs_unresolved/example/example_0001/README.md) |
| C14 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U4 at VCC on 5V | [B3](../../../functional_block_communication_usb_uart_ft231xs_unresolved/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
