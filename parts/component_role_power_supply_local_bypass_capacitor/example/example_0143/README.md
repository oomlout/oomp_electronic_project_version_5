<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Li Po Charger Plus

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0143 · 268023

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B1](../../../functional_block_battery_charger_mcp73833/example/example_0002/README.md) |
| C2 | 10uF | 1 → V_BATT, 2 → GND | Recorded association with U1 at VBAT on V_BATT | [B1](../../../functional_block_battery_charger_mcp73833/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
