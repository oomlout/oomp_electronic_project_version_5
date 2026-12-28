<!-- atlas-category:start -->
# Local bypass capacitor · Red Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0850 · ef4e7d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_edge_red_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → GND, 2 → 5V | Recorded association with U4 at AVCC on 5V | [B9](../../../functional_block_controller_microcontroller_atmega328/example/example_0044/README.md) |
| C12 | 0.1uF | 1 → USBVCC, 2 → GND | Inferred association with U1 at VCC on USBVCC | [B18](../../../functional_block_communication_usb_uart_ft231/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
