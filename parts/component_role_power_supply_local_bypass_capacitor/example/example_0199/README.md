<!-- atlas-category:start -->
# Local bypass capacitor · Photon Battery Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0199 · 3523b4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/README.md) · [Board pattern](../../../board_pattern_battery_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Inferred association with U1 at VDD on 3.3V | [B7](../../../functional_block_battery_fuel_gauge/example/example_0015/README.md) |
| C3 | 4.7uF | 1 → VBAT, 2 → GND | Inferred association with U2 at VBAT on VBAT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0042/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
