<!-- atlas-category:start -->
# Local bypass capacitor · Red Board Artemis Nano

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0200 · 3547f8

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 10nF | 1 → 3.3V, 2 → GND | Inferred association with U6 at VCC on 3.3V | [B25](../../../functional_block_communication_usb_uart_ch340/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
