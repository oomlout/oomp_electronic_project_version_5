<!-- atlas-category:start -->
# Regulating element · Micro Mod Datalogging Carrier Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0025 · 0833c8

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | 3.3V | 1 → VIN, 2 → GND, 3 → QWIIC_PWR_CTRL, 5 → QWIIC_PWR | Primary device in power supply/linear regulator/ap2112k | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0069/README.md) |
| U3 | 3.3V | 1 → VIN, 2 → GND, 3 → PERIPHERAL_PWR_CTRL, 5 → 3.3V_LP | Primary device in power supply/linear regulator/ap2112k | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0070/README.md) |
| U5 | AP7361C-33 | 1 → N$1, 4 → GND, 5 → 3.3V_EN_VE, 8 → VIN, EP → GND | Primary device in power supply/linear regulator | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0040/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
