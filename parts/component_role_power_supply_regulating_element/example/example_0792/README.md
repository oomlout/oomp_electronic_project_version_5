<!-- atlas-category:start -->
# Regulating element · Micro Mod Asset Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0792 · f72512

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U14 | 1.8V/100mA | 1 → 3.3V, 2 → GND, 3 → ICM_PWR, 5 → 1.8V | Primary device in power supply/linear regulator/sp6214 | [B14](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0010/README.md) |
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → ANT_REG_EN, 5 → N$24 | Primary device in power supply/linear regulator/ap2112k | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0155/README.md) |
| U5 | AP7361C-33FGE | 1 → VREG_3.3V, 4 → GND, 5 → N$12, 8 → VIN, EP → GND | Primary device in power supply/linear regulator | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0106/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
