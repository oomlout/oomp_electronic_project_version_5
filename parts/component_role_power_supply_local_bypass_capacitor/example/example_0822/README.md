<!-- atlas-category:start -->
# Local bypass capacitor · XBEE3 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0822 · e4681c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_xbee/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VCC on 3.3V | [B11](../../../functional_block_communication_radio/example/example_0025/README.md) |
| C6 | 4.7uF | 1 → V_BATT, 2 → GND | Inferred association with U2 at VBAT on V_BATT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0066/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
