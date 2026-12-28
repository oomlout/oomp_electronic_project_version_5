<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Bluefruit LE USB Friend

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0430 · 764437

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/README.md) · [Board pattern](../../../board_pattern_radio_bluetooth_usb/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bluefruit_le_usb_friend_and_sniffer_pcb_adafruit_bluefruit_le_usb_friend_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | 1 → 5.0V, 2 → GND | Inferred association with U2 at VCC on 5.0V | [B11](../../../functional_block_communication_usb_uart_ft231/example/example_0002/README.md) |
| C1 | 1uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B10](../../../functional_block_communication_radio_mdbt40/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
