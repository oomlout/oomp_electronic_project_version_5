<!-- atlas-category:start -->
# Regulating element · GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0588 · b7e900

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | APK2112-3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0131/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
