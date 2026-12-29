<!-- atlas-category:start -->
# Local bypass capacitor · ESP-WROOM02-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0942 · 550245

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_esp8266/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCC on +3V3 | [B4](../../../functional_block_communication_usb_uart/example/example_0013/README.md) |
| C5 | 4u7 | 1 → GND, 2 → +3V3 | Recorded association with IC1 at VCC on +3V3 | [B4](../../../functional_block_communication_usb_uart/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
