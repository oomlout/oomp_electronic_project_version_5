<!-- atlas-category:start -->
# Local bypass capacitor · sparkfun battery babysitter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0415 · 72d352

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_gauge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.47uF | 1 → 1.8V, 2 → GND | Recorded association with U2 at VDD on 1.8V | [B2](../../../functional_block_battery_fuel_gauge_bq27441/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
