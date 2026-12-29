<!-- atlas-category:start -->
# Regulating element · LSM303 breakout board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0469 · 94bd53

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_compass/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | 1.8V | 1 → VCC, 2 → GND, 3 → VCC, 4 → Net-(U2-BP), 5 → 1.8V | Primary device in power supply/linear regulator | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0094/README.md) |
| U3 | 3.3V | 1 → VCC, 2 → GND, 3 → VCC, 4 → Net-(U3-BP), 5 → 3.3V | Primary device in power supply/linear regulator | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0095/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
