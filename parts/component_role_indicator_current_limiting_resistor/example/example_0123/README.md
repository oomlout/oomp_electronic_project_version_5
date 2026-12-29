<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Li Po Charger Plus

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0123 · 268023

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1.5k | 1 → N$4, 2 → PG | Only D1 and R3 share N$4 | [B5](../../../functional_block_indicator_activity/example/example_0436/README.md) |
| R2 | 1.5k | 1 → N$5, 2 → STAT2 | Only D2 and R2 share N$5 | [B4](../../../functional_block_indicator_activity/example/example_0435/README.md) |
| R1 | 1.5k | 1 → N$6, 2 → STAT1 | Only D3 and R1 share N$6 | [B6](../../../functional_block_indicator_activity/example/example_0437/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
