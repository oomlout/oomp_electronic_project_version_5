<!-- atlas-category:start -->
# Local bypass capacitor · FTDI Friend Rev B

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0458 · 7cf135

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_b_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → +5V, 2 → GND | Inferred association with IC1 at VCC on +5V | [B7](../../../functional_block_communication_usb_uart_ft232/example/example_0003/README.md) |
| C2 | 0.1uF | 1 → +5V, 2 → GND | Inferred association with IC1 at VCC on +5V | [B7](../../../functional_block_communication_usb_uart_ft232/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
