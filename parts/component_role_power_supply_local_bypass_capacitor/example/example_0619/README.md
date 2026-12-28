<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit Power Boost 500 C

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0619 · ab4e62

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_boost/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VBAT, 2 → GND | Recorded association with U1 at VBAT on VBAT | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0002/README.md) |
| C4 | 0.1uF | 1 → VBAT, 2 → GND | Recorded association with U1 at VBAT on VBAT | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0002/README.md) |
| C6 | 10µF | 1 → VDD1, 2 → GND | Recorded association with U2 at VDD on VDD1 | [B6](../../../functional_block_battery_charger_mcp73831/example/example_0024/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
