<!-- atlas-category:start -->
# Local bypass capacitor · FT232 R Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0253 · 44e0a0

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_ft232_rl_usb_breakout_ft232_r_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U1 at VCC on VCC | [B3](../../../functional_block_communication_usb_uart_ft232/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
