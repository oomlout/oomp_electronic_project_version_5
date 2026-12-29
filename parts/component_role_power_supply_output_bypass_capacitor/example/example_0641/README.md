<!-- atlas-category:start -->
# Output bypass capacitor · ESP-WROOM02-Breakout_v10

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0641 · 550245

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_esp8266/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 100n | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0152/README.md) |
| C8 | 47u | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0152/README.md) |
| C9 | nc | 1 → GND, 2 → +3V3 | Recorded association with IC2 at VOUT on +3V3 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0152/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
